class Service:
    def __init__(self, name):
        self.name = name

    def handle_request(self, request):
        return Response(self.name, request.data)

class Request:
    def __init__(self, data):
        self.data = data

class Response:
    def __init__(self, service_name, data):
        self.service_name = service_name
        self.data = data

class MicroserviceArchitecture:
    def __init__(self):
        self.services = {}

    def add_service(self, service):
        self.services[service.name] = service

    def send_request(self, service_name, request):
        if service_name in self.services:
            return self.services[service_name].handle_request(request)
        else:
            raise Exception("Service not found")

class UserService:
    def get_user(self, user_id):
        return {"id": user_id, "name": "John Doe"}

class OrderService:
    def get_order(self, order_id):
        return {"id": order_id, "total": 100.0}

class PaymentService:
    def process_payment(self, order_id):
        return {"status": "paid", "order_id": order_id}

microservice = MicroserviceArchitecture()
microservice.add_service(Service("user"))
microservice.add_service(Service("order"))
microservice.add_service(Service("payment"))

user_service = UserService()
order_service = OrderService()
payment_service = PaymentService()

request = Request({"user_id": 1})
response = microservice.send_request("user", request)
print(response.service_name, response.data)

request = Request({"order_id": 1})
response = microservice.send_request("order", request)
print(response.service_name, response.data)

request = Request({"order_id": 1})
response = microservice.send_request("payment", request)
print(response.service_name, response.data)

print(user_service.get_user(1))
print(order_service.get_order(1))
print(payment_service.process_payment(1))

class Gateway:
    def __init__(self, microservice):
        self.microservice = microservice

    def send_request(self, service_name, request):
        return self.microservice.send_request(service_name, request)

gateway = Gateway(microservice)
request = Request({"user_id": 1})
response = gateway.send_request("user", request)
print(response.service_name, response.data)

class LoadBalancer:
    def __init__(self, microservice):
        self.microservice = microservice

    def send_request(self, service_name, request):
        return self.microservice.send_request(service_name, request)

load_balancer = LoadBalancer(microservice)
request = Request({"order_id": 1})
response = load_balancer.send_request("order", request)
print(response.service_name, response.data)