class RequestLoggingMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        print("Method:", request.method)
        print("Path:", request.path)

        response = self.get_response(request)

        print("Status Code:", response.status_code)

        return response