"""
Quiz questions and answer mappings for the game recommendation bot.
Each answer maps to FreeToGame API parameters (category, platform, tags).
FreeToGame: https://www.freetogame.com/api-doc - No API key required.
"""

# FreeToGame: platform = pc | browser | all
# FreeToGame: category = mmorpg, shooter, strategy, moba, fighting, card, racing, sports, mmofps, battle-royale, mmo, social, fantasy, sci-fi

QUIZ_QUESTIONS = [
    # Q1: Preferred game genres
    {
        "id": "genre",
        "text": "What type of games do you enjoy most?",
        "options": [
            {"text": "Action & Shooters", "category": "shooter", "tags_ftg": "shooter"},
            {"text": "RPG & MMO", "category": "mmorpg", "tags_ftg": "mmorpg"},
            {"text": "Strategy & Tactics", "category": "strategy", "tags_ftg": "strategy"},
            {"text": "Casual & Card Games", "category": "card", "tags_ftg": "card"},
        ],
    },
    # Q2: Play style
    {
        "id": "playstyle",
        "text": "How do you like to approach games?",
        "options": [
            {"text": "Go in guns blazing", "tags_ftg": "action"},
            {"text": "Think before I act", "tags_ftg": "strategy"},
            {"text": "Explore and discover", "tags_ftg": "open-world"},
            {"text": "Compete with others", "tags_ftg": "pvp"},
        ],
    },
    # Q3: Time available
    {
        "id": "time",
        "text": "How much time can you typically dedicate to gaming per session?",
        "options": [
            {"text": "Quick 15-30 min bursts", "tags_ftg": "casual"},
            {"text": "1-2 hours", "tags_ftg": ""},
            {"text": "3-4 hour sessions", "tags_ftg": ""},
            {"text": "All day if it's good", "tags_ftg": "mmorpg"},
        ],
    },
    # Q4: Solo vs Multiplayer
    {
        "id": "social",
        "text": "Do you prefer playing alone or with others?",
        "options": [
            {"text": "Solo only - my own pace", "tags_ftg": "singleplayer"},
            {"text": "Co-op with friends", "tags_ftg": "co-op"},
            {"text": "Competitive multiplayer", "tags_ftg": "pvp"},
            {"text": "Both solo and multiplayer", "tags_ftg": "mmo"},
        ],
    },
    # Q5: Story vs Action
    {
        "id": "story_vs_action",
        "text": "What matters more to you?",
        "options": [
            {"text": "Deep story and characters", "tags_ftg": "rpg"},
            {"text": "Action and gameplay", "tags_ftg": "action"},
            {"text": "A good balance of both", "tags_ftg": "mmorpg"},
            {"text": "Gameplay only - skip cutscenes", "tags_ftg": "shooter"},
        ],
    },
    # Q6: Competitive vs Casual
    {
        "id": "competition",
        "text": "How competitive do you like your gaming?",
        "options": [
            {"text": "Very competitive - climb ranks", "tags_ftg": "pvp"},
            {"text": "Some competition is fun", "tags_ftg": "multiplayer"},
            {"text": "Casual - just for fun", "tags_ftg": "casual"},
            {"text": "No competition - cooperative only", "tags_ftg": "co-op"},
        ],
    },
    # Q7: Setting preference
    {
        "id": "setting",
        "text": "What setting or theme appeals to you?",
        "options": [
            {"text": "Fantasy (swords, magic, dragons)", "tags_ftg": "fantasy"},
            {"text": "Sci-Fi (space, futuristic)", "tags_ftg": "sci-fi"},
            {"text": "Realistic / Modern", "tags_ftg": "military"},
            {"text": "I love variety", "tags_ftg": ""},
        ],
    },
    # Q8: Platform preference (FreeToGame: pc, browser, all)
    {
        "id": "platform",
        "text": "What do you primarily game on?",
        "options": [
            {"text": "PC (downloaded games)", "platform": "pc"},
            {"text": "Browser (no download)", "platform": "browser"},
            {"text": "Either works", "platform": "all"},
            {"text": "Mobile / Any", "platform": "all"},
        ],
    },
    # Q9: Game pace
    {
        "id": "pace",
        "text": "What pace of gameplay do you prefer?",
        "options": [
            {"text": "Fast and intense", "tags_ftg": "fast-paced"},
            {"text": "Medium - mix of action and calm", "tags_ftg": ""},
            {"text": "Slow and methodical", "tags_ftg": "turn-based"},
            {"text": "Depends on my mood", "tags_ftg": ""},
        ],
    },
    # Q10: Skill level
    {
        "id": "skill",
        "text": "How would you describe your gaming skill level?",
        "options": [
            {"text": "Beginner - prefer easy games", "tags_ftg": "casual"},
            {"text": "Intermediate - normal difficulty", "tags_ftg": ""},
            {"text": "Experienced - I like a challenge", "tags_ftg": "competitive"},
            {"text": "Hardcore - give me the hardest", "tags_ftg": "pvp"},
        ],
    },
    # Q11: Visual style
    {
        "id": "visuals",
        "text": "What visual style do you prefer?",
        "options": [
            {"text": "Realistic / 3D", "tags_ftg": "3d"},
            {"text": "Stylized / Artistic", "tags_ftg": "stylized"},
            {"text": "Pixel art / Retro", "tags_ftg": "2d"},
            {"text": "Doesn't matter to me", "tags_ftg": ""},
        ],
    },
    # Q12: Game type preference
    {
        "id": "type",
        "text": "What style of free-to-play game sounds best?",
        "options": [
            {"text": "Battle Royale", "category": "battle-royale", "tags_ftg": "battle-royale"},
            {"text": "MOBA (team battles)", "category": "moba", "tags_ftg": "moba"},
            {"text": "MMO / Persistent world", "category": "mmorpg", "tags_ftg": "mmorpg"},
            {"text": "Any fun free game", "tags_ftg": ""},
        ],
    },
    # Q13: Content focus
    {
        "id": "content",
        "text": "What draws you to a game?",
        "options": [
            {"text": "Short matches / Rounds", "tags_ftg": "battle-royale"},
            {"text": "Long-term progression", "tags_ftg": "mmorpg"},
            {"text": "Team strategy", "tags_ftg": "moba"},
            {"text": "Open exploration", "tags_ftg": "open-world"},
        ],
    },
    # Q14: Social style
    {
        "id": "social_style",
        "text": "How do you like to play with others?",
        "options": [
            {"text": "Large scale battles", "tags_ftg": "mmofps"},
            {"text": "Small team fights", "tags_ftg": "moba"},
            {"text": "Cooperate on goals", "tags_ftg": "co-op"},
            {"text": "Solo with optional multiplayer", "tags_ftg": "singleplayer"},
        ],
    },
    # Q15: Mood/Atmosphere
    {
        "id": "mood",
        "text": "What mood or atmosphere do you enjoy?",
        "options": [
            {"text": "Intense and competitive", "tags_ftg": "pvp"},
            {"text": "Light and fun", "tags_ftg": "casual"},
            {"text": "Epic and immersive", "tags_ftg": "fantasy"},
            {"text": "Relaxing and chill", "tags_ftg": "casual"},
        ],
    },
]
