"""مولّد تلقائياً — مكتبة scrapingbee لـ APL.

مكتبة scrapingbee للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scrapingbee، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCRAPINGBEE_FUNCS = {
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت": "scrapingbee.client.ScrapingBeeClient",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_امازون_بريسينج": "scrapingbee.client.ScrapingBeeClient.amazon_pricing",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_امازون_سيرتش": "scrapingbee.client.ScrapingBeeClient.amazon_search",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_امازون_ضرب": "scrapingbee.client.ScrapingBeeClient.amazon_product",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_بوست": "scrapingbee.client.ScrapingBeeClient.post",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_تشاتجبت": "scrapingbee.client.ScrapingBeeClient.chatgpt",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_جلب": "scrapingbee.client.ScrapingBeeClient.get",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_جوجل_سيرتش": "scrapingbee.client.ScrapingBeeClient.google_search",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_جيميني": "scrapingbee.client.ScrapingBeeClient.gemini",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_ريكويست": "scrapingbee.client.ScrapingBeeClient.request",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_فاست_سيرتش": "scrapingbee.client.ScrapingBeeClient.fast_search",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_هتمل_ابي": "scrapingbee.client.ScrapingBeeClient.html_api",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_والمارت_سيرتش": "scrapingbee.client.ScrapingBeeClient.walmart_search",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_والمارت_ضرب": "scrapingbee.client.ScrapingBeeClient.walmart_product",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_وساج": "scrapingbee.client.ScrapingBeeClient.usage",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_ياوتوب_سوبتيتليس": "scrapingbee.client.ScrapingBeeClient.youtube_subtitles",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_ياوتوب_سيرتش": "scrapingbee.client.ScrapingBeeClient.youtube_search",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_ياوتوب_ميتاداتا": "scrapingbee.client.ScrapingBeeClient.youtube_metadata",
    "سكرابينجبي_وتيلس_بروسيس_بارامس": "scrapingbee.utils.process_params",
    "سكرابينجبي_وتيلس_بروسيس_جس_سنيبيت": "scrapingbee.utils.process_js_snippet",
    "سكرابينجبي_وتيلس_بروسيس_جسون_سترينجيفي_بارام": "scrapingbee.utils.process_json_stringify_param",
    "سكرابينجبي_وتيلس_بروسيس_كوكيس": "scrapingbee.utils.process_cookies",
    "سكرابينجبي_وتيلس_بروسيس_هيديرس": "scrapingbee.utils.process_headers",
}

SCRAPINGBEE_CONSTS = {
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_FAST_سيرتش_API_URL": "scrapingbee.client.ScrapingBeeClient.FAST_SEARCH_API_URL",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_HTML_API_URL": "scrapingbee.client.ScrapingBeeClient.HTML_API_URL",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_USAGE_API_URL": "scrapingbee.client.ScrapingBeeClient.USAGE_API_URL",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_امازون_بريسينج_API_URL": "scrapingbee.client.ScrapingBeeClient.AMAZON_PRICING_API_URL",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_امازون_سيرتش_API_URL": "scrapingbee.client.ScrapingBeeClient.AMAZON_SEARCH_API_URL",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_امازون_ضرب_API_URL": "scrapingbee.client.ScrapingBeeClient.AMAZON_PRODUCT_API_URL",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_تشاتجبت_API_URL": "scrapingbee.client.ScrapingBeeClient.CHATGPT_API_URL",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_جوجل_API_URL": "scrapingbee.client.ScrapingBeeClient.GOOGLE_API_URL",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_جيميني_API_URL": "scrapingbee.client.ScrapingBeeClient.GEMINI_API_URL",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_والمارت_سيرتش_API_URL": "scrapingbee.client.ScrapingBeeClient.WALMART_SEARCH_API_URL",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_والمارت_ضرب_API_URL": "scrapingbee.client.ScrapingBeeClient.WALMART_PRODUCT_API_URL",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_ياوتوب_سوبتيتليس_API_URL": "scrapingbee.client.ScrapingBeeClient.YOUTUBE_SUBTITLES_API_URL",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_ياوتوب_سيرتش_API_URL": "scrapingbee.client.ScrapingBeeClient.YOUTUBE_SEARCH_API_URL",
    "سكرابينجبي_كلينت_سكرابينج_بي_كلينت_ياوتوب_ميتاداتا_API_URL": "scrapingbee.client.ScrapingBeeClient.YOUTUBE_METADATA_API_URL",
}

IMPORT_MODULES = ['scrapingbee', 'scrapingbee.client', 'scrapingbee.utils']
IMPORT_CHECK = r"(?<![\w.])(?:scrapingbee)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCRAPINGBEE_HELP = [
    "# scrapingbee - مكتبة scrapingbee للغة APL",
]

_SCRAPINGBEE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scrapingbee_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCRAPINGBEE_CONSTS:
        return SCRAPINGBEE_CONSTS[word]
    if word in SCRAPINGBEE_FUNCS:
        return SCRAPINGBEE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCRAPINGBEE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCRAPINGBEE_TOKEN.sub(_scrapingbee_replace, text)
