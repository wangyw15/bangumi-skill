import hashlib
import json
from pathlib import Path
from typing import TypedDict
from zipfile import ZipFile

from httpx import AsyncClient, Timeout
from tqdm import tqdm

class BangumiArchiveVersion(TypedDict):
    browser_download_url: str
    content_type: str
    created_at: str
    digest: str
    id: int
    label: str
    name: str
    node_id: str
    size: int
    updated_at: str
    url: str

class BangumiArchive:
    def __init__(self, proxy: str | None = None) -> None:
        self.client = AsyncClient(
            follow_redirects=True,
            timeout=Timeout(120.0, connect=5.0),
            proxy=proxy,
        )
        self.archive_path = Path(__file__).parent / "archive"
    
    async def get_latest_version(self) -> BangumiArchiveVersion:
        version_url = "https://raw.githubusercontent.com/bangumi/Archive/refs/heads/master/aux/latest.json"
        response = await self.client.get(version_url)
        response.raise_for_status()
        return response.json()

    async def download_archive(self):
        version = await self.get_latest_version()
        archive_file = self.archive_path / version["name"]
        extracted_path = self.archive_path / "data"

        # 下载zip文件
        async with self.client.stream("GET", version["browser_download_url"]) as response:
            with archive_file.open("wb") as f:
                total = int(response.headers.get("Content-Length", 0))
                with tqdm(total=total, unit="B", unit_scale=True) as progress:
                    async for chunk in response.aiter_bytes():
                        progress.update(len(chunk))
                        f.write(chunk)

        # 检查完整性
        print("检查文件完整性")
        digest = "sha256:" + hashlib.sha256(archive_file.read_bytes()).hexdigest()
        print("文件digest: " + digest)
        print("预期digest: " + version["digest"])
        if digest.lower() != version["digest"].lower():
            raise ValueError("Digest not match: " + version["name"])

        # 解压
        with ZipFile(archive_file) as f:
            f.extractall(extracted_path)
        
        # 更改后缀
        for i in extracted_path.glob("*.jsonlines"):
            target_name = i.parent.resolve() / (i.stem + ".jsonl")
            if target_name.exists():
                target_name.unlink()
            i.rename(target_name)

        # 保存版本信息
        with (self.archive_path / "version.json").open("w", encoding="utf-8") as f:
            json.dump(version, f, ensure_ascii=False, indent=4)

    def generate_duckdb_script(self):
        extracted_path = self.archive_path / "data"
        sql_file = self.archive_path / "generate.sql"

        with sql_file.open("w", encoding="utf-8") as f:
            f.write(f"attach 'bangumi.db' as bangumi_db;\n")
            for i in extracted_path.glob("*.jsonl"):
                f.write(f"create table bangumi_db.{i.stem.replace('-', '_')} as select * from '{i.relative_to(self.archive_path)}';\n")


async def main():
    archive = BangumiArchive("http://localhost:7890")
    await archive.download_archive()
    archive.generate_duckdb_script()


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
