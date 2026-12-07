
import cv2
import numpy as np
def display_image(image):
    cv2.imshow("Filtered Image",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
def apply_filter(image,choice):
    result=image.copy()
    if choice=="r":
        result[:,:,0]=0
        result[:,:,1]=0
    elif choice=="b":
        result[:,:,1]=0
        result[:,:,2]=0
    elif choice=="g":
        result[:,:,0]=0
        result[:,:,2]=0
    elif choice=="i":
        result[:,:,2]=cv2.add(result[:,:,2],50)
    elif choice=="d":
        result[:,:,0]=cv2.subtract(result[:,:,0],50)
    elif choice=="up_arrow":
        result[:,:,1]=cv2.add(result[:,:,1],50)
    elif choice=="down_arrow":
        result[:,:,2]=cv2.subtract(result[:,:,2],50)
    return result
def save_image(image):
    name=input("Enter a name for the image (without extension): ")
    name="".join(x for x in name if x.isalnum() or x in "_-")
    if name:
        cv2.imwrite(f"images/{name}.png",image)
        print(f"Image saved as {name}.png")
def interactive_color_filter(path):
    image=cv2.imread(path)
    if image is None:
        print("Error: Image not found!")
        return
    options={"r":"Red Tint","b":"Blue Tint","g":"Green Tint","i":"Increase Red Intensity","d":"Decrease Blue Intensity","up_arrow":"Increase Green Intensity","down_arrow":"Decrease Red Intensity"}
    for key,value in options.items():
        print(key+" - "+value)
    print("q - Quit")
    while True:
        choice=input("Enter your choice: ").lower()
        if choice=="q":
            print("Exiting...")
            break
        elif choice in options:
            filtered_image=apply_filter(image,choice)
            display_image(filtered_image)
            if input("Do you want to save this image? (yes/no): ").lower()=="yes":
                save_image(filtered_image)
        else:
            print("Invalid choice. Please select a valid option.")
interactive_color_filter("website.jpg")
