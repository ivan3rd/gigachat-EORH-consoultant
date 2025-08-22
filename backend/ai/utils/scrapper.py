from trafilatura import fetch_url, extract, html2txt, extract_metadata

from .urls import urls

documents = []

for url in urls:
    downloaded = fetch_url(url)
    documents.append(json.loads(extract(downloaded, output_format="json", with_metadata=True)))

with open(f'{os.path.dirname(__file__)}/documents.json', 'w', encoding='utf-8') as f:
    json.dump(documents, f, ensure_ascii=False, indent=4)
