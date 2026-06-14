import requests

class RequestGenerator():
    
    def __init__(self, api_key:str, url:str):
        self.api_key = api_key
        self.url = url
        
    def RequestGet(self,paramsRequest:dict):
        paramsRequest["appid"] = self.api_key
        response = requests.get(self.url, params = paramsRequest)
        return response.json()
    
def test():
    
    api_key = "b36a15f45fed119f8b0368e4b5e35f0c"
    url = r"https://api.openweathermap.org/data/2.5/air_pollution"
    
    singleRequest = RequestGenerator(api_key= api_key, url=url)
    for i in range(50):
        print(singleRequest.RequestGet({
                    "lat":50.0647+(i*0.018),
                    "lon":19.9450+(i*0.018)}
                ))
if __name__ == "__main__":
    test()
    