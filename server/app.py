from flask import Flask, request, make_response
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

from models import db, Episode, Guest, Appearance

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.json.compact = False

migrate = Migrate(app, db)

db.init_app(app)

@app.route('/episodes')
def get_episodes():
    episodes = []
    for episode in Episode.query.all():
        episodes_dict = episode.to_dict()
        episodes.append(episodes_dict)
    response = make_response(episodes, 200)
    return response

@app.route('/episodes/<int:id>')
def get_episode_by_id(id):
    episode = Episode.query.filter_by(id=id).first()
    if episode:
        episode_dict = {
            "id": episode.id,
            "date": episode.date,
            "number": episode.number,
            "appearances": [appearance.to_dict() for appearance in episode.appearances]
        }
        response = make_response(episode_dict, 200)
    else:
        response = make_response({'error': 'Episode not found'}, 404)
    return response

@app.route('/guests')
def get_guests():
    guests = []
    for guest in Guest.query.all():
        guest_dict = guest.to_dict()
        guests.append(guest_dict)
    response = make_response(guests, 200)
    return response

@app.route('/appearances' , methods=['POST'])
def create_appearance():
    data = request.get_json()
    new_appearance = Appearance(
        rating=data['rating'],
        episode_id=data['episode_id'],
        guest_id=data['guest_id']
    )
    db.session.add(new_appearance)
    db.session.commit()

    response_dict = {
        "id": new_appearance.id,
        "rating": new_appearance.rating,
        "guest_id": new_appearance.guest_id,
        "episode_id": new_appearance.episode_id,
        "episode":{
            "date": new_appearance.episode.date,
            "id": new_appearance.episode.id,
            "number": new_appearance.episode.number
        },
        "guest":{
            "id": new_appearance.guest.id,
            "name": new_appearance.guest.name,
            "occupation": new_appearance.guest.occupation
        }
    }
    response = make_response(response_dict.to_dict(), 201)
    return response

if __name__ == '__main__':
    app.run(port=5555, debug=True)