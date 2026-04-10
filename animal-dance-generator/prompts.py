import random

ANIMALS = [
    "cartoon fox", "cute panda", "animated bear", "fluffy bunny",
    "happy golden retriever", "cartoon cat", "baby penguin", "cartoon frog",
    "cartoon monkey", "fluffy hamster", "animated raccoon", "cute deer",
    "cartoon elephant", "baby duck", "animated parrot", "fluffy corgi",
    "cartoon lion cub", "baby cheetah", "animated hedgehog", "cute axolotl",
    "cartoon capybara", "baby sloth", "animated red panda", "cute otter",
    "cartoon koala", "fluffy arctic fox", "animated chameleon", "cute fennec fox",
]

DANCE_STYLES = [
    "breakdancing with cool spins and freezes",
    "hip-hop dancing with head bobbing and arm waves",
    "doing the robot dance with stiff mechanical movements",
    "ballet dancing with graceful pirouettes",
    "disco dancing with pointing moves and funky steps",
    "moonwalking smoothly across the floor",
    "doing the floss dance back and forth",
    "doing the running man in place",
    "doing the worm across the floor",
    "electric sliding side to side",
    "shuffling with lightning fast footwork",
    "krumping with intense energy and power moves",
    "popping and locking to the beat",
    "doing the dab and whip dance moves",
    "voguing with dramatic runway poses",
    "doing TikTok viral dance moves energetically",
    "doing the macarena with enthusiasm",
    "salsa dancing with hip swings",
]

SETTINGS = [
    "on a vibrant neon-lit dance floor with a spinning disco ball",
    "in a magical glowing enchanted forest with fireflies",
    "on a colorful rainbow stage with confetti falling",
    "in a futuristic neon cyberpunk city street at night",
    "in a candy-colored dreamland with giant lollipops",
    "on a floating island high in the clouds with golden light",
    "in an underwater disco with glowing bubbles and fish watching",
    "in outer space with stars planets and galaxies behind",
    "on a sunny tropical beach at golden hour sunset",
    "in an enchanted castle ballroom with chandeliers",
    "in a retro 80s arcade with flashing screens",
    "on a rooftop overlooking a sparkling city skyline at night",
    "in a mystical glowing cave with crystals everywhere",
    "on a giant lily pad in a glowing magical pond",
]

STYLES = [
    "3D Pixar-style animated",
    "cute chibi cartoon style",
    "vibrant Disney-style animated",
    "colorful cartoon style",
    "adorable claymation style",
    "Studio Ghibli inspired animated",
    "bright Dreamworks animated style",
]

MOODS = [
    "full of energy and pure joy",
    "hilariously funny and entertaining",
    "incredibly cute and charming",
    "perfectly in rhythm with the beat",
    "with infectious happiness and excitement",
    "with big smile and expressive eyes",
    "with maximum silliness and fun",
]

NEGATIVE_PROMPT = (
    "realistic, photorealistic, human, real person, dark, scary, violent, "
    "blurry, low quality, static, boring, text, watermark, ugly, deformed"
)


def build_prompt() -> dict:
    animal = random.choice(ANIMALS)
    dance = random.choice(DANCE_STYLES)
    setting = random.choice(SETTINGS)
    style = random.choice(STYLES)
    mood = random.choice(MOODS)

    prompt = (
        f"{style} {animal} {dance} {setting}, "
        f"{mood}, smooth fluid animation, colorful and vibrant, "
        f"high quality render, dynamic expressive movement, "
        f"adorable character design, perfect loop"
    )

    return {
        "prompt": prompt,
        "negative_prompt": NEGATIVE_PROMPT,
        "animal": animal,
        "dance": dance,
        "setting": setting,
        "style": style,
    }


_TITLE_TEMPLATES = [
    "When animals discovered TikTok 😂",
    "This {animal} has better moves than me 💃",
    "POV: {animal} at the club 🕺",
    "Nobody told the {animal} to stop 😭",
    "The way this {animal} moves... 🎵",
    "This {animal} said it's giving time 💅",
    "Wait for the drop 🎶",
    "This is too cute I can't 😍",
    "The {animal} said SLAY 🔥",
    "When the beat hits just right 🎵",
    "The {animal} said no days off 💪",
    "This lil {animal} is built different 😭",
    "Caught my {animal} practicing at 3am 👀",
    "The {animal} understood the assignment ✅",
    "Main character energy 🌟",
]

_HASHTAG_SETS = [
    "#funnyanimals #dancinganimals #cute #animals #dance #tiktok #viral #animation #foryou",
    "#animaldance #cuteanimals #funny #dancing #cartoon #animated #viral #foryoupage",
    "#dancechallenge #animals #cute #tiktok #trending #funny #animation #adorable #fyp",
    "#cuteanimation #dancinganimals #tiktokanimals #viral #foryoupage #animals #dance #fyp",
    "#animatedanimals #dancevideo #cute #funny #tiktok #viral #trending #animation",
]


def build_caption(animal: str) -> str:
    # Strip style adjectives from animal name for natural-sounding titles
    clean = animal
    for word in ["cartoon", "animated", "cute", "fluffy", "baby", "happy"]:
        clean = clean.replace(word + " ", "")

    title = random.choice(_TITLE_TEMPLATES).replace("{animal}", clean)
    hashtags = random.choice(_HASHTAG_SETS)
    return f"{title}\n\n{hashtags}"
