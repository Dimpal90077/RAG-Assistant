import arxiv

search = arxiv.Search(
    query="large language models",
    max_results=2
)

for i, paper in enumerate(search.results(), 1):
    print("\nResult", i)
    print("Title:", paper.title)
    print("Authors:", [a.name for a in paper.authors])
    print("Summary:", paper.summary[:500])