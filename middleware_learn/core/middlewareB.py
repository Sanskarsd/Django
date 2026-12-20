class MyMiddlelaterB:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        print("Before:", self.__class__.__name__)

        response = self.get_response(request)

        print("After:", self.__class__.__name__)

        return response