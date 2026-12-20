class RequestLoggingMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        print("Method:", request.method)
        print("Path:", request.path)

        response = self.get_response(request)

        print("Status Code:", response.status_code)

        return response

    def process_view(self, request, view_func, view_args, view_kwargs):

        print("View:", view_func.__name__)

        return None

    def process_exception(self, request, exception):

        print("Exception occurred:", exception)

        return None

    def process_template_response(self, request, response):

        print("Template response detected")

        response.context_data['name'] = 'Django Student'

        return response