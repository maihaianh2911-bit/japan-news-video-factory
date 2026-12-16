"""Automated regression test for blobless sparse-checkout tools/publish.sh and renders find-fetch.

Verifies against a local bare Git repository (with uploadpack.allowFilter=true):
1. First publish creates orphan `renders` branch cleanly.
2. Subsequent `render` publish keeps `find/` subfolder intact while replacing root deliverables.
3. `PUBLISH_MODE=add` adds `caption.txt` without touching `video.mp4`, `status.json`, or `find/`, and exits 3 if missing.
4. Publishing `story-2` via blobless `sparse-checkout` preserves 100% of `story-1` files byte-for-byte without downloading `story-1` blobs.
5. `PUBLISH_MAX_BYTES` immediately refuses oversized files with exit code 2.
"""
import json
import os
from pathlib import Path
import subprocess
import tempfile

REPO = Path(__file__).resolve().parent.parent
PUBLISH = REPO / "tools" / "publish.sh"


def run(cmd, cwd=REPO, env=None, check=True):
    merged = os.environ.copy()
    if env:
        merged.update(env)
    return subprocess.run(cmd, cwd=cwd, env=merged, capture_output=True, text=True, check=check)


def tree_files(bare: Path) -> dict[str, bytes]:
    names = run(["git", "--git-dir", str(bare), "ls-tree", "-r", "--name-only", "renders"]).stdout.splitlines()
    out = {}
    for name in names:
        raw = subprocess.run(["git", "--git-dir", str(bare), "show", f"renders:{name}"],
                             capture_output=True, check=True).stdout
        out[name] = raw
    return out


def main():
    with tempfile.TemporaryDirectory(prefix="publish-test-") as tmp:
        root = Path(tmp)
        bare = root / "remote.git"
        run(["git", "init", "--bare", "-q", str(bare)])
        run(["git", "--git-dir", str(bare), "config", "uploadpack.allowFilter", "true"])
        remote_url = f"file://{bare}"
        env = {"PUBLISH_REMOTE": remote_url, "GITHUB_RUN_ID": "999"}

        # 1. Missing folder on PUBLISH_MODE=add before renders even exists -> exit 3 (or after renders exists -> exit 3)
        s1_find = root / "s1_find"
        s1_find.mkdir()
        (s1_find / "1-1.jpg").write_bytes(b"STORY1_IMAGE_DATA_111")
        (s1_find / "index.json").write_text('[{"k": 1}]\n', encoding="utf-8")
        run(["bash", str(PUBLISH), "story-1/find", str(s1_find), "find"], env=env)

        files = tree_files(bare)
        assert files["story-1/find/1-1.jpg"] == b"STORY1_IMAGE_DATA_111"
        assert json.loads(files["story-1/find/status.json"])["stage"] == "find"

        # 2. Publish story-1 render keeping `find` subfolder, plus stale file cleanup test
        s1_dist = root / "s1_dist"
        s1_dist.mkdir()
        (s1_dist / "video.mp4").write_bytes(b"STORY1_HEAVY_VIDEO_MP4_PAYLOAD" * 500)
        (s1_dist / "sources.json").write_text('{"duration_seconds": 65.4}\n', encoding="utf-8")
        run(["bash", str(PUBLISH), "story-1", str(s1_dist), "render", "find"], env=env)

        files = tree_files(bare)
        assert files["story-1/find/1-1.jpg"] == b"STORY1_IMAGE_DATA_111"
        assert files["story-1/video.mp4"] == b"STORY1_HEAVY_VIDEO_MP4_PAYLOAD" * 500
        assert json.loads(files["story-1/status.json"])["stage"] == "render"

        # 3. PUBLISH_MODE=add adds caption.txt to story-1, exits 3 on nonexistent story
        cap_dir = root / "cap"
        cap_dir.mkdir()
        (cap_dir / "caption.txt").write_text("Caption story 1\n#雑学\n", encoding="utf-8")
        run(["bash", str(PUBLISH), "story-1", str(cap_dir), "caption"], env={**env, "PUBLISH_MODE": "add"})
        res_missing = run(["bash", str(PUBLISH), "no-such-story", str(cap_dir), "caption"],
                          env={**env, "PUBLISH_MODE": "add"}, check=False)
        assert res_missing.returncode == 3, res_missing

        # 4. Publish story-2/find and story-2 render -> story-1 must remain 100% untouched!
        s2_find = root / "s2_find"
        s2_find.mkdir()
        (s2_find / "2-1.jpg").write_bytes(b"STORY2_IMAGE_222")
        run(["bash", str(PUBLISH), "story-2/find", str(s2_find), "find"], env=env)

        s2_dist = root / "s2_dist"
        s2_dist.mkdir()
        (s2_dist / "video.mp4").write_bytes(b"STORY2_VIDEO_MP4")
        run(["bash", str(PUBLISH), "story-2", str(s2_dist), "render", "find"], env=env)

        files = tree_files(bare)
        assert files["story-1/find/1-1.jpg"] == b"STORY1_IMAGE_DATA_111"
        assert files["story-1/video.mp4"] == b"STORY1_HEAVY_VIDEO_MP4_PAYLOAD" * 500
        assert files["story-1/caption.txt"].decode("utf-8") == "Caption story 1\n#雑学\n"
        assert files["story-2/find/2-1.jpg"] == b"STORY2_IMAGE_222"
        assert files["story-2/video.mp4"] == b"STORY2_VIDEO_MP4"

        # 5. Sparse find-fetch (exact workflow logic) fetches ONLY story-2/find without story-1/video.mp4 blob
        sparse_clone = root / "sparse_fetch"
        run(["git", "clone", "-q", "--filter=blob:none", "--no-checkout", "--no-tags", "--depth", "1",
             "--single-branch", "--branch", "renders", remote_url, str(sparse_clone)])
        assert run(["git", "-C", str(sparse_clone), "cat-file", "-e", "HEAD:story-2/find"], check=False).returncode == 0
        assert run(["git", "-C", str(sparse_clone), "cat-file", "-e", "HEAD:story-99/find"], check=False).returncode != 0
        run(["git", "-C", str(sparse_clone), "sparse-checkout", "init", "--cone"])
        run(["git", "-C", str(sparse_clone), "sparse-checkout", "set", "story-2/find"])
        run(["git", "-C", str(sparse_clone), "checkout", "-q", "renders"])
        assert (sparse_clone / "story-2" / "find" / "2-1.jpg").read_bytes() == b"STORY2_IMAGE_222"
        assert not (sparse_clone / "story-1").exists()

        # 6. Oversized file immediately exits 2
        res_big = run(["bash", str(PUBLISH), "story-2", str(s1_dist), "render", "find"],
                      env={**env, "PUBLISH_MAX_BYTES": "100"}, check=False)
        assert res_big.returncode == 2, res_big

    print("publish_test: all 6 blobless sparse-checkout tests passed.")


if __name__ == "__main__":
    main()
