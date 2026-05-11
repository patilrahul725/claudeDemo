from datetime import datetime
from app import app, db
from models import Event

def seed_database():
    with app.app_context():
        db.create_all()
        db.session.query(Event).delete()

        events_data = [
            {
                'title': 'New Year Planning Session',
                'description': 'Quarterly goal setting and team alignment',
                'date': datetime(2026, 1, 3).date(),
                'start_time': datetime(2026, 1, 3, 9, 0, 0),
                'end_time': datetime(2026, 1, 3, 10, 0, 0),
            },
            {
                'title': 'Client Onboarding Call',
                'description': 'Welcome call for new enterprise client',
                'date': datetime(2026, 1, 3).date(),
                'start_time': datetime(2026, 1, 3, 11, 30, 0),
                'end_time': datetime(2026, 1, 3, 12, 30, 0),
            },
            {
                'title': 'Infrastructure Review',
                'description': 'Review server costs and capacity planning',
                'date': datetime(2026, 1, 3).date(),
                'start_time': datetime(2026, 1, 3, 14, 0, 0),
                'end_time': datetime(2026, 1, 3, 15, 30, 0),
            },
            {
                'title': 'Product Roadmap Review',
                'description': 'Mid-year roadmap checkpoint with stakeholders',
                'date': datetime(2026, 8, 2).date(),
                'start_time': datetime(2026, 8, 2, 9, 30, 0),
                'end_time': datetime(2026, 8, 2, 11, 0, 0),
            },
            {
                'title': 'Design Sprint Kickoff',
                'description': 'Kickoff for Q3 redesign sprint',
                'date': datetime(2026, 8, 2).date(),
                'start_time': datetime(2026, 8, 2, 13, 0, 0),
                'end_time': datetime(2026, 8, 2, 14, 0, 0),
            },
            {
                'title': 'Weekly Standup',
                'description': 'Team sync and blockers discussion',
                'date': datetime(2026, 8, 2).date(),
                'start_time': datetime(2026, 8, 2, 16, 0, 0),
                'end_time': datetime(2026, 8, 2, 16, 30, 0),
            },
            {
                'title': 'Q3 Retrospective',
                'description': 'Review Q3 outcomes and team feedback',
                'date': datetime(2026, 9, 1).date(),
                'start_time': datetime(2026, 9, 1, 10, 0, 0),
                'end_time': datetime(2026, 9, 1, 11, 30, 0),
            },
            {
                'title': 'Budget Planning Workshop',
                'description': 'Annual budget review for Q4',
                'date': datetime(2026, 9, 1).date(),
                'start_time': datetime(2026, 9, 1, 13, 30, 0),
                'end_time': datetime(2026, 9, 1, 15, 0, 0),
            },
            {
                'title': 'Vendor Negotiation Call',
                'description': 'Contract renewal discussion',
                'date': datetime(2026, 9, 1).date(),
                'start_time': datetime(2026, 9, 1, 15, 30, 0),
                'end_time': datetime(2026, 9, 1, 16, 0, 0),
            },
        ]

        events = [Event(**data) for data in events_data]
        db.session.add_all(events)
        db.session.commit()

        print(f'Seeded {len(events)} events.')


if __name__ == '__main__':
    seed_database()
