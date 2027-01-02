"""dist/*.zip is what claude.ai users upload: it must match skills/<name>/ file for file."""
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def skill_files(name):
    base = ROOT / "skills" / name
    return {
        p.relative_to(base).as_posix(): p.read_bytes()
        for p in base.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts and p.name != ".DS_Store"
    }


class DistZips(unittest.TestCase):
    def test_every_zip_matches_its_skill(self):
        zips = sorted((ROOT / "dist").glob("*.zip"))
        self.assertTrue(zips, "no zips found in dist/")
        for z in zips:
            with self.subTest(zip=z.name), zipfile.ZipFile(z) as f:
                packed = {
                    i.filename.split("/", 1)[1]: f.read(i)
                    for i in f.infolist()
                    if not i.is_dir()
                }
                source = skill_files(z.stem)
                self.assertEqual(sorted(packed), sorted(source))
                self.assertEqual([n for n in source if packed[n] != source[n]], [])


if __name__ == "__main__":
    unittest.main()
