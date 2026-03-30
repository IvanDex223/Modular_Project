import asyncio
from googletrans import Translator

def process_logic(a, b, c):
    nums = [a, b, c]
    cubes = [x**3 if x > 0 else 0 for x in nums]
    positives = [x**3 for x in nums if x > 0]
    comparison = ""
    if len(positives) >= 2:
        if positives[0] < positives[1]: comparison = f"{positives[0]} < {positives[1]}"
        elif positives[0] > positives[1]: comparison = f"{positives[0]} > {positives[1]}"
        else: comparison = f"{positives[0]} = {positives[1]}"
    return cubes, comparison

async def translate_text(text, target_lang):
    if target_lang not in ['uk', 'en']: target_lang = 'uk'
    try:
        translator = Translator()
        loop = asyncio.get_event_loop()
        res = await loop.run_in_executor(None, lambda: translator.translate(text, dest=target_lang))
        return res.text
    except: return text