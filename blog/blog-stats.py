import pathlib

posted = pathlib.Path("content").glob("2*/*")
posted = sorted(list(map(lambda p: list(map(int, p)), map(lambda p: p.parts[1:], posted))))
((first_year, first_month), (last_year, last_month)) = posted[0], posted[-1]

year, month = first_year, first_month

while year <= last_year or (year == last_year and month >= last_month):
    directory = pathlib.Path("content") / f"{year}" / f"{month:02}"
    posts = list(directory.glob("*.gmi"))
    words = 0
    for post in posts:
        words += len(post.read_text().split())
    print(",".join(map(str, (year, month, len(posts), words))))
    month += 1
    if month == 13:
        month = 1
        year += 1
