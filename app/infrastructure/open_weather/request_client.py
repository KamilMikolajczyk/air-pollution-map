import requests

class RequestGenerator():
    
    def __init__(self, api_key:str, url:str):
        self.api_key = api_key
        self.url = url
        
    def request_get(self, params_request: dict):
        request_params = dict(params_request)
        request_params["appid"] = self.api_key
        response = requests.get(self.url, params=request_params, timeout=15)
        response.raise_for_status()
        return response.json()

    def RequestGet(self,paramsRequest:dict):
        return self.request_get(paramsRequest)
    
def test():
    
    api_key = ""
    url = r"https://api.openweathermap.org/data/2.5/air_pollution"
    if not api_key:
        raise RuntimeError("Set api_key before running this manual test.")
    
    singleRequest = RequestGenerator(api_key= api_key, url=url)
    for i in range(50):
        print(singleRequest.RequestGet({
                    "lat":50.0647+(i*0.018),
                    "lon":19.9450+(i*0.018)}
                ))
if __name__ == "__main__":
    test()
    
