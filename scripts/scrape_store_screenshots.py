#!/usr/bin/env python3
"""
Google Play 商店截图抓取脚本（免费，零 API 额度消耗）
用法: python3 scrape_store_screenshots.py <app_id> [--output json|list|urls]
"""
import google_play_scraper, argparse, json, sys

def get_screenshots(app_id, lang="en", country="us"):
    try:
        result = google_play_scraper.app(app_id, lang=lang, country=country)
        return result
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return None

def main():
    parser = argparse.ArgumentParser(description="Scrape Google Play store screenshots")
    parser.add_argument("app_id", help="Google Play app ID or iOS numeric ID")
    parser.add_argument("--lang", default="en")
    parser.add_argument("--country", default="us")
    parser.add_argument("--output", choices=["json", "list", "urls"], default="json")
    args = parser.parse_args()
    data = get_screenshots(args.app_id, args.lang, args.country)
    if not data:
        sys.exit(1)
    screenshots = data.get("screenshots", [])
    if args.output == "urls":
        for s in screenshots: print(s)
    elif args.output == "list":
        result = {
            "title": data.get("title", ""),
            "developer": data.get("developer", ""),
            "installs": data.get("installs", ""),
            "score": data.get("score", 0),
            "ratings": data.get("ratings", 0),
            "screenshot_count": len(screenshots),
            "screenshots": screenshots,
            "video": data.get("video", ""),
            "videoImage": data.get("videoImage", ""),
            "updated": data.get("updated", 0),
        }
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(json.dumps(data, indent=2, ensure_ascii=False, default=str))

if __name__ == "__main__":
    main()
