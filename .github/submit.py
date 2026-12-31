"""Only publish fixed paths. Never check out, unpack or execute contributed files."""
from pathlib import Path, PurePosixPath
import base64
import hashlib
import io
import json
import os
import re
import sys
import urllib.request
import zipfile

MAX = 32_000_000


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def parse_issue(issue):
    title = issue["title"]
    require(title.startswith("[Robot] "), "标题必须以 [Robot] 开头")
    name = title[8:].strip()
    require(0 < len(name) <= 100 and name.isprintable(), "请填写机体名")
    body = issue["body"] or ""
    require("- [x] 我有权公开分享这份机体文件。" in body, "请确认公开授权")
    links = re.findall(r"\((https://github\.com/user-attachments/files/[0-9]+/[a-zA-Z0-9%._~-]+\.zip)\)", body)
    require(len(links) == 1, "需要一个 GitHub ZIP 附件，请使用英文文件名和 .zip 后缀")
    return name, links[0]


def check_archive(raw):
    require(len(raw) <= MAX, "文件超过 32 MB")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        entries = z.infolist()
        require(0 < len(entries) <= 512 and sum(f.file_size for f in entries) <= 64_000_000, "ZIP 内容超限")
        names = set()
        for f in entries:
            path = PurePosixPath(f.filename)
            require(not path.is_absolute() and '..' not in path.parts and '\\' not in f.filename, "文件路径无效")
            if f.is_dir():
                continue
            require(f.filename not in names and path.suffix in ('.urdf', '.stl', '.obj', '.STL', '.OBJ', '.soulrig'), "重复或不支持的文件")
            names.add(f.filename)
        if len(names) == 1 and next(iter(names)).endswith('.soulrig'):
            with z.open(next(iter(names))) as f:
                data = f.read(MAX + 1)
            require(len(data) <= MAX, "机体超过 32 MB")
            rig = json.loads(data)
            require(isinstance(rig, dict) and isinstance(rig.get('links'), list) and 1 <= len(rig['links']) <= 128, "机体文件格式错误")
            return 'robot.soulrig', data
        require(sum(n.endswith('.urdf') for n in names) == 1 and not any(n.endswith('.soulrig') for n in names), "需要一个 URDF")
        return 'robot.zip', raw


def prepare(issue):
    name, url = parse_issue(issue)
    with urllib.request.urlopen(url, timeout=35) as r:
        raw = r.read(MAX + 1)
    file, data = check_archive(raw)
    manifest = dict(version=1, name=name, files=[dict(file=file, size=len(data), sha256=hashlib.sha256(data).hexdigest())])
    Path(file).write_bytes(data)
    Path('robot.json').write_text(json.dumps(manifest, ensure_ascii=False), encoding='utf8')


def create(endpoint, payload):
    url = 'https://api.github.com/repos/SnowStain/ARTINX-Soul-Robots/git/' + endpoint
    request = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={
        'Content-Type': 'application/json', 'Authorization': 'Bearer ' + os.environ['GH_TOKEN']})
    with urllib.request.urlopen(request, timeout=60) as r:
        return json.load(r)


def publish(number):
    require(type(number) is int and number > 0, 'invalid issue')
    file = json.loads(Path('robot.json').read_bytes())['files'][0]['file']
    require(file in ('robot.zip', 'robot.soulrig'), 'invalid file')
    entries = []
    for path in ['robot.json', file]:
        data = base64.b64encode(Path(path).read_bytes()).decode('ascii')
        sha = create('blobs', dict(content=data, encoding='base64'))['sha']
        entries.append(dict(path=path, mode='100644', type='blob', sha=sha))
    tree = create('trees', dict(tree=entries))['sha']
    sha = create('commits', dict(message=f'Community robot #{number}', tree=tree, parents=[]))['sha']
    create('refs', dict(ref=f'refs/heads/community/{number}', sha=sha))
    print(f'Published community/{number} at {sha}')


if __name__ == '__main__':
    event = json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_bytes())
    require(event['action'] == 'opened' and event['repository']['full_name'] == 'SnowStain/ARTINX-Soul-Robots', 'Unexpected event')
    if sys.argv[1] == 'prepare':
        prepare(event['issue'])
    elif sys.argv[1] == 'publish':
        publish(event['issue']['number'])
