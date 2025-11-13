import json
import random
from lxml import etree
from jsonschema import validate


def duration_to_seconds(duration_str: str) -> int:
    minutes, seconds = duration_str.split(":")
    return int(minutes) * 60 + int(seconds)


def transform_xml(xslt_path, xml_path, output_path):
    xml_tree = etree.parse(xml_path)
    xslt_tree = etree.parse(xslt_path)
    transform = etree.XSLT(xslt_tree)
    result = transform(xml_tree)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(str(result))
    print(f"[XSLT] Сохранён файл: {output_path}")


def run_xpath_queries(xml_path):
    print("\n=== XPath-запросы (1.2) ===")
    tree = etree.parse(xml_path)
    root = tree.getroot()

    print("\n(a) Альбомы жанра 'Metal':")
    albums_metal = root.xpath("/musicCollection/album[genres/genre = 'Metal']/title/text()")
    for title in albums_metal:
        print(" -", title)

    print("\n(b) Жанры исполнителя 'Neon Skyline':")
    genres_for_artist = root.xpath("/musicCollection/album[artists/artist = 'Neon Skyline']/genres/genre/text()")
    for g in sorted(set(genres_for_artist)):
        print(" -", g)

    print("\n(c) Альбомы с треками > 5 минут:")
    albums_long = root.xpath(
        "/musicCollection/album[tracks/track[(number(substring-before(duration, ':')) * 60 + "
        "number(substring-after(duration, ':'))) > 300]]/title/text()"
    )
    for title in albums_long:
        print(" -", title)

    N = 5
    print(f"\n(d) Список воспроизведения из первых {N} треков (XPath, без рандома):")
    playlist_tracks = root.xpath(f"(//track)[position() <= {N}]")
    for i, track in enumerate(playlist_tracks, start=1):
        album_title = track.getparent().getparent().findtext("title")
        track_title = track.findtext("title")
        duration = track.findtext("duration")
        print(f" {i}. {album_title} - {track_title} ({duration})")

    print("\n(e) Названия третьего трека для альбомов с >= 3 треками:")
    third_tracks = root.xpath(
        "/musicCollection/album[count(tracks/track) >= 3]/tracks/track[position() = 3]/title/text()"
    )
    for title in third_tracks:
        print(" -", title)


def validate_xml_with_xsd(xml_path, xsd_path):
    print("\n=== Валидация XML по XSD (1.4) ===")
    xml_tree = etree.parse(xml_path)
    xsd_tree = etree.parse(xsd_path)
    schema = etree.XMLSchema(xsd_tree)
    schema.assertValid(xml_tree)
    print("XML валиден относительно XSD")

def json_queries(json_path, schema_path):
    print("\n=== JSON и JSON Schema (1.7–1.8) ===")

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    with open(schema_path, "r", encoding="utf-8") as f:
        schema = json.load(f)

    validate(instance=data, schema=schema)
    print("[JSON] Файл валиден относительно JSON Schema")

    albums = data["albums"]

    print("\n(1.8 a) Альбомы жанра 'Metal':")
    for album in albums:
        if "Metal" in album["genres"]:
            print(" -", album["title"])

    print("\n(1.8 b) Жанры исполнителя 'Neon Skyline':")
    genres_set = set()
    for album in albums:
        if "Neon Skyline" in album["artists"]:
            for g in album["genres"]:
                genres_set.add(g)
    for g in sorted(genres_set):
        print(" -", g)

    print("\n(1.8 c) Альбомы с треками > 5 минут:")
    for album in albums:
        has_long_track = any(
            duration_to_seconds(track["duration"]) > 300
            for track in album["tracks"]
        )
        if has_long_track:
            print(" -", album["title"])

    N = 5
    print(f"\n(1.8 d) Случайный плейлист из {N} треков:")
    all_tracks = []
    for album in albums:
        for track in album["tracks"]:
            all_tracks.append({
                "album": album["title"],
                "title": track["title"],
                "duration": track["duration"]
            })

    if N > len(all_tracks):
        N = len(all_tracks)
    playlist = random.sample(all_tracks, N)

    for i, track in enumerate(playlist, start=1):
        print(f" {i}. {track['album']} - {track['title']} ({track['duration']})")

    print("\n(1.8 e) Альбомы с >= 3 треками и общим временем > 15 минут:")

    for album in albums:
        track_count = len(album["tracks"])
        total_seconds = sum(duration_to_seconds(t["duration"]) for t in album["tracks"])

        if track_count >= 3 and total_seconds > 15 * 60:
            minutes = total_seconds // 60
            seconds = total_seconds % 60
            print(f" - {album['title']}: треков={track_count}, общая длительность={minutes:02d}:{seconds:02d}")



if __name__ == "__main__":
    xml_file = "albums.xml"

    transform_xml("albums_to_txt.xsl", xml_file, "albums.txt")
    transform_xml("albums_to_html.xsl", xml_file, "albums.html")
    transform_xml("albums_to_json.xsl", xml_file, "albums.json")

    # XPath-запросы
    run_xpath_queries(xml_file)

    # валидация XML по XSD
    validate_xml_with_xsd(xml_file, "albums.xsd")

    # JSON + JSON Schema + запросы
    json_queries("albums.json", "albums.schema.json")
