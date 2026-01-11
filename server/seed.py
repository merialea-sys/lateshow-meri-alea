from random import randint, choice as rc

from faker import Faker

from app import app
from models import db, Episode, Guest, Appearance

fake = Faker()

with app.app_context():

    Appearance.query.delete()
    Guest.query.delete()
    Episode.query.delete()

    episodes = []
    for i in range(10):
        episode = Episode(date=fake.date(), number=i+1)
        episodes.append(episode)

    db.session.add_all(episodes)
    
    guests = []
    for i in range(10):
        guest = Guest(name=fake.name())
        guests.append(guest)

    db.session.add_all(guests)
    db.session.commit()

    appearances = []
    for i in range(20):
        appearance = Appearance(
            rating=randint(1, 5),
            episode_id=rc(episodes).id,
            guest_id=rc(guests).id
        )
        appearances.append(appearance)
    db.session.add_all(appearances)
    db.session.commit()