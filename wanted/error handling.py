import math
def process_data():
    try:
        file_name= "hstu_data.txt"
        with open("hstu_data.txt", "r") as file:
            data=file.read().split(",")
            print(f"we have found the data and the data is {data}")
    except FileNotFoundError:
        print("X are a name er to kono file khuje paoya jaini to")
    except ValueError:
        print("are akhane to datar to kono thik nai data gula tara tari thik koro")
    finally:
        print("the data processing has finished")
process_data()