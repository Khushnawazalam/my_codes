while(True):
    Interface = input("Enter the Interface :")
    Decrition = input("Enter the Description :")
    BW = input("Enter the Bandwidth in Kbps:")
    Speed = input("Enter the Speed in Kbps:")
    config = f"config t \n interface {Interface} \n Description {Decrition} \n Speed {Speed} \n Bandwidth {BW}"
    print(config)

    choice = input("Do you want to continue:(Yes/No)")
    if choice.lower()=="yes":
        continue
    else:
        break

  

