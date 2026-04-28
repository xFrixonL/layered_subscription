class SubscriptionService:
    TAX_RATE = 1.15
    PLAN_PRICES = {
        'Basic': 10.0,
        'Gold': 20.0
    }

    def __init__(self, repository):
        self.repository = repository

    def calculate_total(self, plan):
        base_price = self.PLAN_PRICES.get(plan, 0.0)
        return round(base_price * self.TAX_RATE, 2)

    def create_subscription(self, nombre, email, plan):
        subscriptions = self.repository.get_all()
        new_id = max([s['id'] for s in subscriptions], default=0) + 1
        
        total = self.calculate_total(plan)
        
        new_sub = {
            'id': new_id,
            'nombre': nombre,
            'email': email,
            'plan': plan,
            'total': total
        }
        
        subscriptions.append(new_sub)
        self.repository.save_all(subscriptions)

    def delete_subscription(self, sub_id):
        subscriptions = self.repository.get_all()
        filtered_subs = [s for s in subscriptions if s['id'] != sub_id]
        self.repository.save_all(filtered_subs)
        
    def update_subscription(self, sub_id, nombre, email, plan):
        subscriptions = self.repository.get_all()
        for sub in subscriptions:
            if sub['id'] == sub_id:
                sub['nombre'] = nombre
                sub['email'] = email
                sub['plan'] = plan
                sub['total'] = self.calculate_total(plan)
                break
        
        self.repository.save_all(subscriptions)

    def get_subscription_by_id(self, sub_id):
        subscriptions = self.repository.get_all()
        return next((s for s in subscriptions if s['id'] == sub_id), None)