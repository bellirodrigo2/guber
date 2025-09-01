from server.app import app
from server.application.internal_access import is_passenger
from server.microservice.is_passenger import is_passenger_client

app.dependency_overrides[is_passenger] = is_passenger_client
