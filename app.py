from flask import Flask
from repositories import SubscriptionRepository
from services import SubscriptionService
from controllers import SubscriptionController

app = Flask(__name__)

repo = SubscriptionRepository('storage/subscriptions.json')
service = SubscriptionService(repo)
controller = SubscriptionController(service)

@app.route('/')
def index_route():
    return controller.index()

@app.route('/save', methods=['POST'])
def save_route():
    return controller.save()

@app.route('/delete/<int:sub_id>')
def delete_route(sub_id):
    return controller.delete(sub_id)

if __name__ == '__main__':
    app.run(debug=True)