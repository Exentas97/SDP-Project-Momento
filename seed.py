"""Fill Momento with a demo account.

Run:  python seed.py
Login: demo / demo1234   (running it again resets only the demo account)
"""
from datetime import date, timedelta

from momento import config
from momento.core import MomentoCore

USERNAME, PASSWORD = "demo", "demo1234"


def sample_memories(today):
    """(title, days ago, mood, location, story)"""
    return [
        ("Beach evening", 11, "happy", "Seaside",
         "We reached the beach just before sunset. Everyone ran into the water with their shoes still on, "
         "and we stayed until the stars came out."),
        ("Mum's birthday", 25, "excited", "Home",
         "Baked a cake for the first time. It leaned to one side but Mum said it was the best one ever."),
        ("First rain of winter", 37, "nostalgic", "Balcony",
         "Sat with tea and watched the rain for an hour. Smelled like childhood."),
        ("Old bookshop find", 51, "calm", "City market",
         "Found a second-hand copy of a book I read in school, with someone's notes in the margins."),
        ("Graduation day", 160 + 365, "excited", "University hall",
         "Threw our caps so high one never came back down. Group photo took forty minutes."),
        ("Rainy exam week", 200 + 365, "sad", "Dorm room",
         "Five exams in six days and it rained every one of them. Survived."),
        ("Hill trip with cousins", 2 * 365, "calm", "Hill country",
         "Three days in the hills. No phone signal, lots of card games, and the clearest sky I've seen."),
        ("First day at university", 120 + 3 * 365, "excited", "Campus",
         "Got lost twice looking for room 204. Met two people who are now my best friends."),
    ]


def main():
    core = MomentoCore(config.DATA_DIR)
    old = core.users.find_by_username(USERNAME)
    if old:
        core.users.delete(old.id)  # its memories go too (ON DELETE CASCADE)
    user = core.auth.register("Demo User", USERNAME, PASSWORD, PASSWORD)
    today = date.today()
    for title, days_ago, mood, place, story in sample_memories(today):
        core.memory_service.create_memory(user.id, {
            "title": title, "memory_date": (today - timedelta(days=days_ago)).isoformat(),
            "mood": mood, "location": place, "description": story})
    core.close()
    print(f"Demo data ready. Log in with  {USERNAME} / {PASSWORD}")


if __name__ == "__main__":
    main()
