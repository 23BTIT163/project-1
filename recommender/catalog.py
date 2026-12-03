"""
Movie type (mood/genre) and language catalog for filtering and discovery.

The pre-built ``demo_model`` only contains 6,248 high-vote films without an
``original_language`` column, and has very few regional Indian titles. This
module supplies:
- Friendly movie-type / mood definitions (Comedy, Emotion, Love, Fear, etc.)
  mapped to TMDB genres.
- Language definitions (English, Telugu, Kannada, Tamil, Hindi, etc.).
- A curated multilingual catalog so regional language + mood discovery works
  out of the box alongside the trained model.
"""

import json
from difflib import get_close_matches
from urllib.parse import quote, quote_plus

MOVIE_TYPES = [
    {
        'key': 'comedy',
        'label': 'Comedy',
        'icon': '😄',
        'genres': {'comedy'},
    },
    {
        'key': 'emotion',
        'label': 'Emotion',
        'icon': '😢',
        'genres': {'drama'},
    },
    {
        'key': 'love',
        'label': 'Love',
        'icon': '❤️',
        'genres': {'romance'},
    },
    {
        'key': 'fear',
        'label': 'Fear',
        'icon': '😱',
        'genres': {'horror', 'thriller'},
    },
    {
        'key': 'action',
        'label': 'Action',
        'icon': '💥',
        'genres': {'action'},
    },
    {
        'key': 'thriller',
        'label': 'Thriller',
        'icon': '🔪',
        'genres': {'thriller', 'crime'},
    },
    {
        'key': 'mystery',
        'label': 'Mystery',
        'icon': '🕵️',
        'genres': {'mystery'},
    },
    {
        'key': 'sci-fi',
        'label': 'Sci-Fi',
        'icon': '🚀',
        'genres': {'sciencefiction', 'science fiction'},
    },
    {
        'key': 'family',
        'label': 'Family',
        'icon': '👨‍👩‍👧‍👦',
        'genres': {'family'},
    },
    {
        'key': 'adventure',
        'label': 'Adventure',
        'icon': '🧭',
        'genres': {'adventure'},
    },
    {
        'key': 'animation',
        'label': 'Animation',
        'icon': '🎨',
        'genres': {'animation'},
    },
    {
        'key': 'fantasy',
        'label': 'Fantasy',
        'icon': '✨',
        'genres': {'fantasy'},
    },
]

MOVIE_TYPE_MAP = {item['key']: item for item in MOVIE_TYPES}

LANGUAGES = [
    {'code': 'en', 'label': 'English'},
    {'code': 'te', 'label': 'Telugu'},
    {'code': 'kn', 'label': 'Kannada'},
    {'code': 'ta', 'label': 'Tamil'},
    {'code': 'hi', 'label': 'Hindi'},
    {'code': 'ml', 'label': 'Malayalam'},
    {'code': 'ko', 'label': 'Korean'},
    {'code': 'ja', 'label': 'Japanese'},
    {'code': 'es', 'label': 'Spanish'},
    {'code': 'fr', 'label': 'French'},
]

LANGUAGE_MAP = {item['code']: item['label'] for item in LANGUAGES}
LANGUAGE_NAME_TO_CODE = {item['label'].lower(): item['code'] for item in LANGUAGES}


def normalize_language(value: str | None) -> str:
    """Normalize a language code or name (e.g. 'Telugu' or 'te') to its ISO code."""
    if not value:
        return ''
    cleaned = str(value).strip().lower()
    if cleaned in LANGUAGE_MAP:
        return cleaned
    return LANGUAGE_NAME_TO_CODE.get(cleaned, cleaned)


def normalize_movie_type(value: str | None) -> str:
    """Normalize a movie type / mood key or label to its canonical key."""
    if not value:
        return ''
    cleaned = str(value).strip().lower()
    if cleaned in MOVIE_TYPE_MAP:
        return cleaned
    for item in MOVIE_TYPES:
        if item['label'].lower() == cleaned:
            return item['key']
    return ''


def genre_matches_type(genres: list[str], movie_type_key: str) -> bool:
    """Return True if any genre in ``genres`` matches the requested movie type."""
    type_info = MOVIE_TYPE_MAP.get(movie_type_key)
    if not type_info:
        return True
    target = type_info['genres']
    normalized = {str(g).strip().lower().replace(' ', '') for g in genres}
    target_compact = {t.replace(' ', '') for t in target}
    return bool(normalized & target_compact)


# Curated multilingual regional movies so users can discover Telugu, Kannada,
# Tamil, Hindi, Malayalam, Korean, Japanese, etc. films by mood/type even with
# the compact demo_model.
CURATED_MOVIES = [
    # --- Telugu (te) ---
    {
        'title': 'Jathi Ratnalu',
        'year': '2021',
        'language': 'te',
        'genres': ['Comedy'],
        'moods': ['comedy'],
        'production': 'Swapna Cinema',
        'rating': 7.4,
        'votes': 3200,
        'overview': 'Three carefree friends from Jogipet move to Hyderabad in search of better lives, only to land in a hilarious political conspiracy.',
        'imdb_id': 'tt11509760',
    },
    {
        'title': 'Ee Nagaraniki Emaindi',
        'year': '2018',
        'language': 'te',
        'genres': ['Comedy', 'Drama'],
        'moods': ['comedy', 'emotion'],
        'production': 'Suresh Productions',
        'rating': 7.9,
        'votes': 5400,
        'overview': 'Four childhood friends who once dreamed of making films reunite for a Goa trip and rediscover friendship and their passion.',
        'imdb_id': 'tt8108206',
    },
    {
        'title': 'F2: Fun and Frustration',
        'year': '2019',
        'language': 'te',
        'genres': ['Comedy', 'Family'],
        'moods': ['comedy', 'family'],
        'production': 'Sri Venkateswara Creations',
        'rating': 6.4,
        'votes': 2900,
        'overview': 'Two husbands team up to escape the everyday chaos of married life, leading to a series of comic misunderstandings.',
        'imdb_id': 'tt8575152',
    },
    {
        'title': 'Jersey',
        'year': '2019',
        'language': 'te',
        'genres': ['Drama', 'Family'],
        'moods': ['emotion', 'family'],
        'production': 'Sithara Entertainments',
        'rating': 8.5,
        'votes': 14000,
        'overview': 'A failed cricketer in his late thirties decides to return to the game to fulfill his young son’s wish for a jersey.',
        'imdb_id': 'tt8948790',
    },
    {
        'title': 'Mahanati',
        'year': '2018',
        'language': 'te',
        'genres': ['Drama'],
        'moods': ['emotion'],
        'production': 'Vyjayanthi Movies',
        'rating': 8.4,
        'votes': 9800,
        'overview': 'The poignant life story of legendary South Indian actress Savitri, tracing her rise to stardom and personal struggles.',
        'imdb_id': 'tt7465992',
    },
    {
        'title': 'C/o Kancharapalem',
        'year': '2018',
        'language': 'te',
        'genres': ['Drama', 'Romance'],
        'moods': ['emotion', 'love'],
        'production': 'Paruchuri Vijaya Praveena Arts',
        'rating': 8.8,
        'votes': 8100,
        'overview': 'Four interwoven stories of love, longing, and social barriers set in a small Visakhapatnam neighborhood.',
        'imdb_id': 'tt7391996',
    },
    {
        'title': 'Sita Ramam',
        'year': '2022',
        'language': 'te',
        'genres': ['Romance', 'Drama'],
        'moods': ['love', 'emotion'],
        'production': 'Vyjayanthi Movies',
        'rating': 8.5,
        'votes': 16000,
        'overview': 'An orphaned soldier stationed at the Kashmir border receives a love letter from Sita, sparking an unforgettable romance across decades.',
        'imdb_id': 'tt20850406',
    },
    {
        'title': 'Geetha Govindam',
        'year': '2018',
        'language': 'te',
        'genres': ['Romance', 'Comedy'],
        'moods': ['love', 'comedy'],
        'production': 'GA2 Pictures',
        'rating': 7.7,
        'votes': 7200,
    'overview': 'An earnest young lecturer falls for an independent woman, but a misunderstanding turns their budding romance upside down.',
        'imdb_id': 'tt8749576',
    },
    {
        'title': 'Arundhati',
        'year': '2009',
        'language': 'te',
        'genres': ['Horror', 'Thriller', 'Fantasy'],
        'moods': ['fear', 'thriller', 'fantasy'],
        'production': 'Mallemala Entertainments',
        'rating': 7.4,
        'votes': 4500,
        'overview': 'A young woman returns to her ancestral palace and must confront a vengeful dark spirit tied to her past life.',
        'imdb_id': 'tt1372681',
    },
    {
        'title': 'Masooda',
        'year': '2022',
        'language': 'te',
        'genres': ['Horror', 'Thriller'],
        'moods': ['fear', 'thriller'],
        'production': 'Swadharm Entertainment',
        'rating': 7.2,
        'votes': 2600,
        'overview': 'A timid software engineer helps his neighbor save her daughter from a terrifying demonic possession.',
        'imdb_id': 'tt15847644',
    },
    {
        'title': 'RRR',
        'year': '2022',
        'language': 'te',
        'genres': ['Action', 'Drama', 'Adventure'],
        'moods': ['action', 'emotion', 'adventure'],
        'production': 'DVV Entertainment',
        'rating': 7.8,
        'votes': 1068,
        'overview': 'A fearless revolutionary and an officer in the British force forge an unbreakable friendship before destiny pits them against each other.',
        'imdb_id': 'tt8178634',
    },
    {
        'title': 'Baahubali: The Beginning',
        'year': '2015',
        'language': 'te',
        'genres': ['Action', 'Adventure', 'Fantasy'],
        'moods': ['action', 'adventure', 'fantasy'],
        'production': 'Arka Media Works',
        'rating': 8.0,
        'votes': 24000,
        'overview': 'A young man raised in a remote village discovers his royal heritage and the epic battle for the kingdom of Mahishmati.',
        'imdb_id': 'tt2631186',
    },
    {
        'title': 'Evaru',
        'year': '2019',
        'language': 'te',
        'genres': ['Mystery', 'Thriller'],
        'moods': ['mystery', 'thriller', 'fear'],
        'production': 'PVP Cinema',
        'rating': 8.1,
        'votes': 6300,
        'overview': 'A corrupt cop investigates the murder of a senior officer, uncovering layers of deception with every twist.',
        'imdb_id': 'tt10738184',
    },

    # --- Kannada (kn) ---
    {
        'title': 'Kirik Party',
        'year': '2016',
        'language': 'kn',
        'genres': ['Comedy', 'Romance', 'Drama'],
        'moods': ['comedy', 'love', 'emotion'],
        'production': 'Paramvah Studios',
        'rating': 8.2,
        'votes': 6800,
        'overview': 'A mischievous engineering student navigates hostel pranks, first love, and life-changing friendships.',
        'imdb_id': 'tt6380520',
    },
    {
        'title': 'Sarkari Hi. Pra. Shaale, Kasaragodu',
        'year': '2018',
        'language': 'kn',
        'genres': ['Comedy', 'Drama', 'Family'],
        'moods': ['comedy', 'emotion', 'family'],
        'production': 'Rishab Shetty Films',
        'rating': 8.7,
        'votes': 5200,
        'overview': 'Students and villagers band together with humor and heart to save their beloved Kannada-medium school from shutting down.',
        'imdb_id': 'tt8847952',
    },
    {
        'title': '777 Charlie',
        'year': '2022',
        'language': 'kn',
        'genres': ['Drama', 'Adventure', 'Family'],
        'moods': ['emotion', 'adventure', 'family'],
        'production': 'Paramvah Studios',
        'rating': 8.7,
        'votes': 19000,
        'overview': 'A lonely, grumpy factory worker’s life is transformed when a spirited stray Labrador enters his home.',
        'imdb_id': 'tt7466810',
    },
    {
        'title': 'Sapta Sagaradaache Ello - Side A',
        'year': '2023',
        'language': 'kn',
        'genres': ['Romance', 'Drama'],
        'moods': ['love', 'emotion'],
        'production': 'Paramvah Studios',
        'rating': 8.2,
        'votes': 7500,
        'overview': 'Manu and Priya’s tender love story is tested when a fateful decision sends Manu to prison for years.',
        'imdb_id': 'tt11992428',
    },
    {
        'title': 'Dia',
        'year': '2020',
        'language': 'kn',
        'genres': ['Romance', 'Drama'],
        'moods': ['love', 'emotion'],
        'production': 'Sri Swarnalatha Productions',
        'rating': 8.1,
        'votes': 6400,
        'overview': 'An introverted college girl finds love after years of hesitation, only for fate to test her heart.',
        'imdb_id': 'tt11755346',
    },
    {
        'title': 'Mungaru Male',
        'year': '2006',
        'language': 'kn',
        'genres': ['Romance', 'Drama'],
        'moods': ['love', 'emotion'],
        'production': 'E. K. Entertainers',
        'rating': 8.3,
        'votes': 4900,
        'overview': 'A young man falls deeply in love with a woman engaged to someone else during a monsoon trip to Madikeri.',
        'imdb_id': 'tt1230445',
    },
    {
        'title': 'U Turn',
        'year': '2016',
        'language': 'kn',
        'genres': ['Mystery', 'Thriller', 'Horror'],
        'moods': ['fear', 'mystery', 'thriller'],
        'production': 'Pawan Kumar Studios',
        'rating': 7.5,
        'votes': 5100,
        'overview': 'A journalist investigating traffic rule-breakers on a flyover discovers a chilling pattern of mysterious deaths.',
        'imdb_id': 'tt5756176',
    },
    {
        'title': 'Shhh!',
        'year': '1993',
        'language': 'kn',
        'genres': ['Horror', 'Mystery', 'Comedy'],
        'moods': ['fear', 'mystery', 'comedy'],
        'production': 'Shree Bhavani Creations',
        'rating': 8.2,
        'votes': 2100,
        'overview': 'A film crew shooting at an eerie bungalow encounters a masked killer and supernatural scares.',
        'imdb_id': 'tt0318688',
    },
    {
        'title': 'Kantara',
        'year': '2022',
        'language': 'kn',
        'genres': ['Action', 'Drama', 'Thriller'],
        'moods': ['action', 'emotion', 'fear', 'mystery'],
        'production': 'Hombale Films',
        'rating': 8.2,
        'votes': 22000,
        'overview': 'A fiery rebel clashes with an upright forest officer in a coastal village bound by ancestral folklore and divine spirits.',
        'imdb_id': 'tt15327088',
    },
    {
        'title': 'K.G.F: Chapter 1',
        'year': '2018',
        'language': 'kn',
        'genres': ['Action', 'Drama'],
        'moods': ['action', 'emotion'],
        'production': 'Hombale Films',
        'rating': 8.2,
        'votes': 26000,
        'overview': 'An ambitious young man rises from the streets of Mumbai to infiltrate the brutal Kolar Gold Fields.',
        'imdb_id': 'tt7838252',
    },
    {
        'title': 'Garuda Gamana Vrishabha Vahana',
        'year': '2021',
        'language': 'kn',
        'genres': ['Crime', 'Thriller', 'Drama'],
        'moods': ['thriller', 'emotion'],
        'production': 'Lighter Buddha Films',
        'rating': 8.4,
        'votes': 8900,
        'overview': 'Two childhood friends rise to power in Mangalore’s underworld until ego and betrayal tear them apart.',
        'imdb_id': 'tt12304568',
    },

    # --- Tamil (ta) ---
    {
        'title': 'Panchathanthiram',
        'year': '2002',
        'language': 'ta',
        'genres': ['Comedy'],
        'moods': ['comedy'],
        'production': 'P. L. Thenappan',
        'rating': 8.4,
        'votes': 4700,
        'overview': 'A group of friends tries to reunite a couple during a wild weekend getaway, leading to nonstop comic chaos.',
        'imdb_id': 'tt0363870',
    },
    {
        'title': 'Soodhu Kavvum',
        'year': '2013',
        'language': 'ta',
        'genres': ['Comedy', 'Crime', 'Thriller'],
        'moods': ['comedy', 'thriller'],
        'production': 'Thirukumaran Entertainment',
        'rating': 8.3,
        'votes': 7600,
        'overview': 'A small-time kidnapper with strict rules takes on a politician’s son, who turns out to be orchestrating his own abduction.',
        'imdb_id': 'tt2877108',
    },
    {
        'title': '96',
        'year': '2018',
        'language': 'ta',
        'genres': ['Romance', 'Drama'],
        'moods': ['love', 'emotion'],
        'production': 'Madras Enterprises',
        'rating': 8.5,
        'votes': 15000,
        'overview': 'Two high school sweethearts meet at a class reunion twenty-two years later and spend one bittersweet night together.',
        'imdb_id': 'tt7019842',
    },
    {
        'title': 'Vinnaithaandi Varuvaayaa',
        'year': '2010',
        'language': 'ta',
        'genres': ['Romance', 'Drama'],
        'moods': ['love', 'emotion'],
        'production': 'Escape Artists Motion Pictures',
        'rating': 8.1,
        'votes': 6900,
        'overview': 'An aspiring filmmaker falls in love with a woman torn between her feelings and her family’s expectations.',
        'imdb_id': 'tt1609168',
    },
    {
        'title': 'Anbe Sivam',
        'year': '2003',
        'language': 'ta',
        'genres': ['Drama', 'Comedy'],
        'moods': ['emotion', 'comedy'],
        'production': 'Lakshmi Movie Makers',
        'rating': 8.7,
        'votes': 11000,
        'overview': 'Two polar-opposite travelers forced to share a journey discover compassion, humor, and the true meaning of love.',
        'imdb_id': 'tt0367495',
    },
    {
        'title': 'Soorarai Pottru',
        'year': '2020',
        'language': 'ta',
        'genres': ['Drama'],
        'moods': ['emotion'],
        'production': '2D Entertainment',
        'rating': 8.7,
        'votes': 18000,
        'overview': 'A determined young man from a small village fights corrupt systems to launch an affordable airline for everyday people.',
        'imdb_id': 'tt10189514',
    },
    {
        'title': 'Pizza',
        'year': '2012',
        'language': 'ta',
        'genres': ['Horror', 'Thriller', 'Mystery'],
        'moods': ['fear', 'thriller', 'mystery'],
        'production': 'Thirukumaran Entertainment',
        'rating': 8.0,
        'votes': 6200,
        'overview': 'A pizza delivery boy gets trapped inside a mysterious mansion where terrifying events unfold.',
        'imdb_id': 'tt2585562',
    },
    {
        'title': 'Ratsasan',
        'year': '2018',
        'language': 'ta',
        'genres': ['Thriller', 'Mystery', 'Crime'],
        'moods': ['fear', 'thriller', 'mystery'],
        'production': 'Axess Film Factory',
        'rating': 8.3,
        'votes': 17000,
        'overview': 'An aspiring filmmaker becomes a police officer and hunts a chilling serial killer targeting schoolgirls.',
        'imdb_id': 'tt7060344',
    },
    {
        'title': 'Vikram',
        'year': '2022',
        'language': 'ta',
        'genres': ['Action', 'Thriller'],
        'moods': ['action', 'thriller'],
        'production': 'Raaj Kamal Films International',
        'rating': 8.3,
        'votes': 21000,
        'overview': 'A special investigator uncovers a masked vigilante network while tracking down a ruthless drug syndicate.',
        'imdb_id': 'tt9179430',
    },

    # --- Hindi (hi) ---
    {
        'title': '3 Idiots',
        'year': '2009',
        'language': 'hi',
        'genres': ['Comedy', 'Drama'],
        'moods': ['comedy', 'emotion'],
        'production': 'Vinod Chopra Films',
        'rating': 8.4,
        'votes': 2154,
        'overview': 'Two friends embark on a quest to find their long-lost college buddy who inspired them to think differently.',
        'imdb_id': 'tt1187043',
    },
    {
        'title': 'Hera Pheri',
        'year': '2000',
        'language': 'hi',
        'genres': ['Comedy'],
        'moods': ['comedy'],
        'production': 'Base Industries Group',
        'rating': 8.2,
        'votes': 14000,
        'overview': 'Three down-on-their-luck roommates stumble into a wrong-number ransom call and hatch a hilarious get-rich-quick scheme.',
        'imdb_id': 'tt0242519',
    },
    {
        'title': 'Taare Zameen Par',
        'year': '2007',
        'language': 'hi',
        'genres': ['Drama', 'Family'],
        'moods': ['emotion', 'family'],
        'production': 'Aamir Khan Productions',
        'rating': 8.3,
        'votes': 19000,
        'overview': 'An imaginative eight-year-old boy struggling with dyslexia finds hope through a compassionate art teacher.',
        'imdb_id': 'tt0986264',
    },
    {
        'title': 'Dilwale Dulhania Le Jayenge',
        'year': '1995',
        'language': 'hi',
        'genres': ['Romance', 'Drama'],
        'moods': ['love', 'emotion'],
        'production': 'Yash Raj Films',
        'rating': 8.0,
        'votes': 12000,
        'overview': 'Two young Indians fall in love during a European trip, and Raj travels to India to win over Simran’s traditional family.',
        'imdb_id': 'tt0112870',
    },
    {
        'title': 'Tumbbad',
        'year': '2018',
        'language': 'hi',
        'genres': ['Horror', 'Fantasy', 'Drama'],
        'moods': ['fear', 'fantasy', 'emotion'],
        'production': 'Sohum Shah Films',
        'rating': 8.2,
        'votes': 16000,
        'overview': 'A family’s greed leads them to a cursed ancestral treasure guarded by a terrifying mythological entity.',
        'imdb_id': 'tt8239946',
    },
    {
        'title': 'Stree',
        'year': '2018',
        'language': 'hi',
        'genres': ['Horror', 'Comedy'],
        'moods': ['fear', 'comedy'],
        'production': 'Maddock Films',
        'rating': 7.5,
        'votes': 9800,
        'overview': 'In a small town haunted by a spirit who abducts men during an annual festival, a tailor tries to solve the mystery.',
        'imdb_id': 'tt8108202',
    },
    {
        'title': 'Dangal',
        'year': '2016',
        'language': 'hi',
        'genres': ['Drama', 'Family', 'Action'],
        'moods': ['emotion', 'family', 'action'],
        'production': 'Aamir Khan Productions',
        'rating': 8.3,
        'votes': 863,
        'overview': 'A former wrestler trains his daughters to become world-class champions against all social odds.',
        'imdb_id': 'tt5074352',
    },

    # --- Malayalam (ml) ---
    {
        'title': 'Kumbalangi Nights',
        'year': '2019',
        'language': 'ml',
        'genres': ['Drama', 'Comedy', 'Romance'],
        'moods': ['emotion', 'comedy', 'love'],
        'production': 'Fahadh Faasil and Friends',
        'rating': 8.5,
        'votes': 9200,
        'overview': 'Four estranged brothers living in a coastal village learn to care for one another when love and conflict arrive.',
        'imdb_id': 'tt8413338',
    },
    {
        'title': 'Premam',
        'year': '2015',
        'language': 'ml',
        'genres': ['Romance', 'Comedy', 'Drama'],
        'moods': ['love', 'comedy', 'emotion'],
        'production': 'Anwar Rasheed Entertainment',
        'rating': 8.3,
        'votes': 11000,
        'overview': 'Follows George through three distinct stages of love, heartbreak, and friendship from adolescence to adulthood.',
        'imdb_id': 'tt4679210',
    },
    {
        'title': 'Bramayugam',
        'year': '2024',
        'language': 'ml',
        'genres': ['Horror', 'Mystery', 'Thriller'],
        'moods': ['fear', 'mystery', 'thriller'],
        'production': 'Night Shift Studios',
        'rating': 7.8,
        'votes': 4800,
        'overview': 'A folk singer escaping slavery stumbles into a decaying mansion ruled by a sinister master of dark magic.',
        'imdb_id': 'tt27431598',
    },
    {
        'title': 'Drishyam',
        'year': '2013',
        'language': 'ml',
        'genres': ['Thriller', 'Mystery', 'Drama'],
        'moods': ['thriller', 'mystery', 'emotion'],
        'production': 'Aashirvad Cinemas',
        'rating': 8.3,
        'votes': 13000,
        'overview': 'A devoted father uses his love of cinema to protect his family after an unexpected crime threatens everything.',
        'imdb_id': 'tt3417422',
    },

    # --- Korean (ko) ---
    {
        'title': 'Parasite',
        'year': '2019',
        'language': 'ko',
        'genres': ['Thriller', 'Drama', 'Comedy'],
        'moods': ['thriller', 'emotion', 'comedy'],
        'production': 'Barunson E&A',
        'rating': 8.5,
        'votes': 17000,
        'overview': 'A struggling family infiltrates a wealthy household one by one, sparking an unpredictable clash of classes.',
        'imdb_id': 'tt6751668',
    },
    {
        'title': 'Train to Busan',
        'year': '2016',
        'language': 'ko',
        'genres': ['Horror', 'Action', 'Thriller'],
        'moods': ['fear', 'action', 'thriller', 'emotion'],
        'production': 'Next Entertainment World',
        'rating': 7.6,
        'votes': 16000,
        'overview': 'A father and his young daughter fight to survive a sudden zombie outbreak aboard a speeding train.',
        'imdb_id': 'tt5700672',
    },

    # --- Japanese (ja) ---
    {
        'title': 'Your Name.',
        'year': '2016',
        'language': 'ja',
        'genres': ['Animation', 'Romance', 'Drama'],
        'moods': ['love', 'emotion', 'animation', 'fantasy'],
        'production': 'CoMix Wave Films',
        'rating': 8.4,
        'votes': 11000,
        'overview': 'Two teenagers mysteriously swap bodies across time and distance, forging a deep bond as they try to meet.',
        'imdb_id': 'tt5311514',
    },
    {
        'title': 'Spirited Away',
        'year': '2001',
        'language': 'ja',
        'genres': ['Animation', 'Fantasy', 'Family'],
        'moods': ['animation', 'fantasy', 'family', 'adventure'],
        'production': 'Studio Ghibli',
        'rating': 8.6,
        'votes': 15000,
        'overview': 'A young girl wanders into a world of spirits and must find the courage to rescue her transformed parents.',
        'imdb_id': 'tt0245429',
    },

    # --- Spanish (es) ---
    {
        'title': 'The Secret in Their Eyes',
        'year': '2009',
        'language': 'es',
        'genres': ['Mystery', 'Thriller', 'Romance'],
        'moods': ['mystery', 'thriller', 'love', 'emotion'],
        'production': '100 Bares',
        'rating': 8.2,
        'votes': 9500,
        'overview': 'A retired legal counselor writes a novel about an unsolved murder case and an unspoken love from decades past.',
        'imdb_id': 'tt1305806',
    },

    # --- French (fr) ---
    {
        'title': 'The Intouchables',
        'year': '2011',
        'language': 'fr',
        'genres': ['Comedy', 'Drama'],
        'moods': ['comedy', 'emotion'],
        'production': 'Quad Productions',
        'rating': 8.5,
        'votes': 16000,
        'overview': 'An unlikely friendship blossoms between a wealthy quadriplegic aristocrat and his street-smart caregiver.',
        'imdb_id': 'tt1675434',
    },
]


def parse_emotion_weights(raw_weights, fallback_type: str = '') -> dict[str, int]:
    """Parse ``{emotion_key: weight_1_to_10}`` from JSON string or dict."""
    parsed: dict[str, int] = {}
    if isinstance(raw_weights, str) and raw_weights.strip():
        try:
            raw_weights = json.loads(raw_weights)
        except (ValueError, TypeError):
            raw_weights = {}

    if isinstance(raw_weights, dict):
        for key, val in raw_weights.items():
            norm_key = normalize_movie_type(key)
            if not norm_key:
                continue
            try:
                weight = int(round(float(val)))
            except (ValueError, TypeError):
                continue
            if weight > 0:
                parsed[norm_key] = max(1, min(10, weight))

    if not parsed and fallback_type:
        norm_fallback = normalize_movie_type(fallback_type)
        if norm_fallback:
            parsed[norm_fallback] = 10

    return parsed


def emotion_percentages(weights: dict[str, int]) -> list[dict]:
    """Return selected emotions with their weight (out of 10) and % share."""
    if not weights:
        return []
    total = sum(weights.values()) or 1
    items = []
    for key, weight in weights.items():
        info = MOVIE_TYPE_MAP.get(key)
        if not info:
            continue
        items.append({
            'key': key,
            'label': info['label'],
            'icon': info['icon'],
            'weight': weight,
            'percent': round((weight / total) * 100),
        })
    return items


def score_genres_with_weights(
    genres: list[str],
    weights: dict[str, int],
    moods: list[str] | None = None,
) -> float:
    """Return a [0.0, 1.0] match score for a movie against weighted emotions."""
    if not weights:
        return 1.0
    total = sum(weights.values()) or 1
    mood_set = {str(m).strip().lower() for m in (moods or [])}
    matched_weight = 0
    for key, weight in weights.items():
        if key in mood_set or genre_matches_type(genres, key):
            matched_weight += weight
    return matched_weight / total


def search_curated_movies(query: str, n: int = 10) -> list[str]:
    """Search curated regional movie titles by prefix then substring."""
    lowered = query.strip().lower()
    if not lowered:
        return []
    prefix, substring = [], []
    for movie in CURATED_MOVIES:
        title = movie['title']
        title_lower = title.lower()
        if title_lower.startswith(lowered):
            prefix.append(title)
        elif lowered in title_lower:
            substring.append(title)
    prefix.sort(key=len)
    substring.sort(key=len)
    return (prefix + substring)[:n]


def find_curated_movie(title: str) -> dict | None:
    """Resolve a query to a curated movie dict if one matches."""
    query = title.strip()
    if not query:
        return None
    lowered = query.lower()

    for movie in CURATED_MOVIES:
        if movie['title'].lower() == lowered:
            return movie

    prefix = [m for m in CURATED_MOVIES if m['title'].lower().startswith(lowered)]
    if prefix:
        return min(prefix, key=lambda m: len(m['title']))

    substring = [m for m in CURATED_MOVIES if lowered in m['title'].lower()]
    if substring:
        return min(substring, key=lambda m: len(m['title']))

    titles = [m['title'] for m in CURATED_MOVIES]
    matches = get_close_matches(query, titles, n=1, cutoff=0.6)
    if matches:
        match_lower = matches[0].lower()
        for movie in CURATED_MOVIES:
            if movie['title'].lower() == match_lower:
                return movie
    return None


def format_curated_payload(movie: dict, match_score: float | None = None) -> dict:
    """Format a curated movie dict into the same card payload shape used by views."""
    title = movie['title']
    imdb_id = movie.get('imdb_id')
    rating = float(movie['rating']) if movie.get('rating') is not None else None
    votes = movie.get('votes')
    overview = movie.get('overview', '')
    genres = movie.get('genres', [])
    lang_code = movie.get('language', '')
    sim_pct = max(0, min(100, round(match_score * 100))) if match_score is not None else None

    return {
        'title': title,
        'release_date': movie.get('year', ''),
        'year': movie.get('year', ''),
        'production': movie.get('production', 'Unknown'),
        'genre_list': genres[:3],
        'genres': ', '.join(genres[:3]) or 'N/A',
        'language': LANGUAGE_MAP.get(lang_code, lang_code.upper() if lang_code else ''),
        'rating': f"{rating:.1f}/10" if rating is not None else 'N/A',
        'rating_value': round(rating, 1) if rating is not None else None,
        'votes': f"{int(votes):,}" if votes is not None else 'N/A',
        'similarity_score': f"{match_score:.3f}" if match_score is not None else None,
        'similarity_percent': sim_pct,
        'overview': (overview[:180].rstrip() + '...') if len(overview) > 180 else overview,
        'imdb_id': imdb_id,
        'poster_url': None,
        'google_link': 'https://www.google.com/search?q=' + quote_plus(f"{title} movie"),
        'imdb_link': f"https://www.imdb.com/title/{quote(str(imdb_id))}/" if imdb_id else None,
    }


def discover_curated(
    movie_type: str = '',
    language: str = '',
    n: int = 15,
    weights: dict[str, int] | None = None,
) -> list[dict]:
    """Return curated movies matching the requested emotions/weights and/or language."""
    active_weights = weights or parse_emotion_weights(None, fallback_type=movie_type)
    norm_lang = normalize_language(language)

    scored = []
    for movie in CURATED_MOVIES:
        if norm_lang and movie.get('language') != norm_lang:
            continue
        if active_weights:
            match_score = score_genres_with_weights(
                movie.get('genres', []), active_weights, movie.get('moods', [])
            )
            if match_score <= 0:
                continue
        else:
            match_score = None
        scored.append((movie, match_score))

    scored.sort(
        key=lambda item: (
            item[1] if item[1] is not None else 1.0,
            item[0].get('rating', 0),
            item[0].get('votes', 0),
        ),
        reverse=True,
    )
    return [format_curated_payload(m, score) for m, score in scored[:n]]


def recommend_curated_for_genres(
    source_genres: list[str],
    language: str = '',
    weights: dict[str, int] | None = None,
    exclude_title: str = '',
    n: int = 15,
) -> list[dict]:
    """Recommend curated regional movies matching a seed film's genres and optional weights."""
    norm_lang = normalize_language(language)
    source_norm = {str(g).strip().lower().replace(' ', '') for g in source_genres}
    exclude_lower = exclude_title.strip().lower()

    scored = []
    for movie in CURATED_MOVIES:
        if exclude_lower and movie['title'].lower() == exclude_lower:
            continue
        if norm_lang and movie.get('language') != norm_lang:
            continue

        cand_genres = {str(g).strip().lower().replace(' ', '') for g in movie.get('genres', [])}
        if weights:
            emotion_score = score_genres_with_weights(
                movie.get('genres', []), weights, movie.get('moods', [])
            )
            if emotion_score <= 0:
                continue
        else:
            emotion_score = 0.0

        overlap = len(source_norm & cand_genres) / max(len(source_norm | cand_genres), 1)
        combined = (0.65 * emotion_score + 0.35 * overlap) if weights else overlap
        if not weights and overlap == 0 and norm_lang:
            # Still include top films in the requested regional language if genre overlap is 0.
            combined = 0.1
        if combined > 0:
            scored.append((movie, min(0.99, max(0.15, combined))))

    scored.sort(
        key=lambda item: (item[1], item[0].get('rating', 0)),
        reverse=True,
    )
    return [format_curated_payload(m, score) for m, score in scored[:n]]
