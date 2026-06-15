from app.domain.models.pollution import Pollution
from app.domain.models.air_components import AIRComponents



def main():
    com_1 = AIRComponents()
    test_sample = Pollution(10.1, 10.1, 4, 1779633834,com_1)
    print(test_sample)



if __name__ == "__main__":
    
    main()
