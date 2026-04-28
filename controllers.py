from flask import render_template, request, redirect, url_for

class SubscriptionController:
    def __init__(self, service):
        self.service = service

    def index(self):
        edit_id = request.args.get('edit_id')
        edit_item = None
        if edit_id:
            edit_item = self.service.get_subscription_by_id(int(edit_id))

        subscriptions = self.service.repository.get_all()
        return render_template('index.html', 
                               subscriptions=subscriptions, 
                               edit_item=edit_item)

    def save(self):
        accion = request.form.get('accion')
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        plan = request.form.get('plan')

        if accion == 'crear':
            self.service.create_subscription(nombre, email, plan)
        elif accion == 'editar':
            sub_id = int(request.form.get('id'))
            self.service.update_subscription(sub_id, nombre, email, plan)
            
        return redirect(url_for('index_route'))

    def delete(self, sub_id):
        self.service.delete_subscription(sub_id)
        return redirect(url_for('index_route'))