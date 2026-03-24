from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Dance Data
dance_data = {
    "bharatanatyam": {
        "name": "BHARATANATYAM",
        "img": "bharatanatyam.jpg",
        "desc": """Bharatanatyam is a classical Indian dance form from Tamil Nadu, combining intricate footwork, expressive gestures, and storytelling rooted in Hindu religious traditions. Bharatanatyam traces its origins to the temples of Tamil Nadu in South India and is considered one of the oldest classical dance forms in India, with references dating back to the Natya Shastra (200 BCE–200 CE) and the Tamil epic Silappatikaram (2nd century CE). Originally known as Sadiraattam, it was performed exclusively in temples by Devadasis, women dedicated to temple service, as a form of devotion and ritual expression. Temple sculptures from the 6th to 9th centuries CE depict Bharatanatyam postures, highlighting its refined artistic development."""
    },
    "kuchipudi": {
        "name": "KUCHIPUDI",
        "img": "kuchipudi.jpg",
        "desc": """One of the eight major Indian classical dance forms. It originated in Kuchipudi, a village in the Indian state of Andhra Pradesh. Kuchipudi is a dance-drama performance, with its roots in the ancient Hindu Sanskrit text of Natya Shastra (c. 500 BCE—500 CE). It developed as a religious art linked to traveling bards, temples and spiritual beliefs, like all major classical dances of India. Evidence of Kuchipudi's existence in an older version is found in copper inscriptions of the 10th century, and by the 15th century in texts such as the Machupalli Kaifat.[8][9] Kuchipudi tradition holds that Narahari Tirtha – a sanyassin of Dvaita Vedanta persuasion,[10] and his disciple, an orphan named Siddhendra Yogi, founded and systematized the modern version of Kuchipudi in the 17th century. Kuchipudi largely developed as a Krishna-oriented Vaishnavism tradition, and it is known by the name of Bhagavata Mela in Thanjavur."""
    },
    "mohiniyattam": {
        "name": "MOHINIYATTAM",
        "img": "mohiniyattam.jpg",
        "desc": """Mohiniyattom is a classical dance form from Kerala that embodies grace, devotion, and feminine beauty. The name itself comes from Mohini, the enchanting female form of Lord Vishnu, and attom, meaning dance. Traditionally performed in temples, it was conceived as a spiritual offering, expressing themes of love, devotion, and surrender to the divine. Unlike vigorous dance styles, Mohiniyattom is characterized by gentle, flowing movements that resemble the swaying of palm trees and the rippling of Kerala’s backwaters. Its choreography emphasizes subtle facial expressions and delicate hand gestures, which together narrate stories drawn from Hindu mythology, especially those centered on Vishnu and Krishna."""
    },
    "kathakali": {
        "name": "KATHAKALI",
        "img": "kathakali.jpg",
        "desc": """Kathakali is a classical dance-drama from Kerala that stands out for its grandeur, vigor, and theatrical storytelling. Developed in the 17th century, it brings to life episodes from Hindu epics like the Ramayana and Mahabharata through a powerful blend of dance, acting, music, and ritual. Performers wear elaborate costumes and striking facial makeup, each color symbolizing the nature of the character—green for noble heroes, red for evil, black for hunters, and yellow for gentle figures. The towering headgear and painted faces transform dancers into living sculptures. Unlike softer forms such as Mohiniyattom, Kathakali is marked by strong, martial movements and exaggerated expressions, relying on codified hand gestures (mudras) and facial emotions (navarasas) to narrate stories. The performance is accompanied by traditional Carnatic music, with percussion instruments like the chenda and maddalam driving its rhythm. Historically performed overnight in temple courtyards, Kathakali today is recognized worldwide as one of India’s great classical traditions, admired for its visual splendor and spiritual depth. The dancer’s appearance """
    },
    "kathak": {
        "name": "KATHAK",
        "img": "kathak.jpg",
        "desc": """Kathak is a classical dance form from North India that is renowned for its intricate footwork, graceful spins, and expressive storytelling. The word Kathak comes from katha, meaning story, and the dance evolved as a way for performers, known as Kathakars, to narrate tales from epics like the Ramayana and Mahabharata. Over time, it absorbed influences from temple traditions, Mughal courts, and Persian culture, blending devotional themes with elements of elegance and sophistication. Kathak is performed with rhythmic footwork synchronized to the beats of the tabla, graceful hand gestures, and expressive facial movements that convey emotion and narrative. Dancers often wear ankle bells (ghungroos) to highlight the rhythmic patterns, and the performance is accompanied by Hindustani classical music. Today, Kathak is celebrated both as a spiritual art form and as a vibrant stage performance, admired for its balance of storytelling and technical brilliance."""
    },
    "odissi": {
        "name": "ODISSI",
        "img": "odissi.jpg",
        "desc": """Classical dance from Odisha, one of the oldest surviving dance traditions in India. Rooted in temple rituals, it was originally performed as an offering to deities, especially Lord Jagannath. Odissi is distinguished by its lyrical grace, sculpturesque poses, and fluid torso movements that resemble the carvings found on ancient temple walls. The dance follows the principles of the Natya Shastra and combines devotional expression (bhakti rasa) with intricate rhythm and storytelling. Its choreography often depicts episodes from the life of Krishna, blending spirituality with artistry. The costume typically includes a brightly colored sari with silver jewelry, and the music is based on Odissi classical tradition, closely related to Hindustani and Carnatic styles. Odissi is celebrated for its ability to merge devotion, sculpture-like stillness, and flowing movement into a seamless performance, making it both a spiritual practice and a cultural treasure"""
    }
}

# Events
events = [
      {
        "id": "bharatanatyam",
        "name": "Bharatanatyam Night",
        "artist": "Meenakshi Iyer",
        "img": "bharatanatyam.jpg",
        "date": "April 10",
        "time": "6 PM",
        "price": "₹500"
    },
    {
        "id": "kathak",
        "name": "Kathak Festival",
        "artist": "Rahul Sharma",
        "img": "kathak.jpg",
        "date": "April 12",
        "time": "7 PM",
        "price": "₹600"
    },
    {
        "id": "odissi",
        "name": "Odissi Evening",
        "artist": "Ananya Das",
        "img": "odissi.jpg",
        "date": "April 15",
        "time": "5 PM",
        "price": "₹550"
    }
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/dances')
def dances():
    return render_template('dances.html', dances=dance_data)

@app.route('/dance/<name>')
def dance_detail(name):
    return render_template('dance_detail.html', dance=dance_data[name])

@app.route('/events')
def event_page():
    return render_template('events.html', events=events)

@app.route('/book/<event_id>')
def book(event_id):
    return render_template('booking.html', event=event_id)

@app.route('/confirm', methods=['POST'])
def confirm():
    name = request.form.get('name')
    email = request.form.get('email')
    mobile = request.form.get('mobile')
    event = request.form.get('event')

    import random
    ref = random.randint(10000,99999)

    return render_template(
        'confirmation.html',
        name=name,
        email=email,
        mobile=mobile,
        event=event,
        ref=ref
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)