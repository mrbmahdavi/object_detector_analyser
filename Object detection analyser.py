
detections = [
    {"class": "Goblin", "confidence": 0.95,
     "bbox": (10, 20, 50, 80)},

    {"class": "Knight", "confidence": 0.87,
     "bbox": (100, 120, 150, 200)},

    {"class": "Goblin", "confidence": 0.45,
     "bbox": (200, 150, 240, 190)},

    {"class": "Archer", "confidence": 0.92,
     "bbox": (300, 100, 340, 170)},

    {"class": "Goblin", "confidence": 0.81,
     "bbox": (15, 25, 55, 85)},

    {"class": "Knight", "confidence": 0.72,
     "bbox": (110, 130, 160, 210)},

    {"class": "Archer", "confidence": 0.65,
     "bbox": (310, 110, 350, 180)},

    {"class": "Giant", "confidence": 0.98,
     "bbox": (400, 200, 480, 320)},

    {"class": "Giant", "confidence": 0.76,
     "bbox": (410, 210, 490, 330)},

    {"class": "Barbarian", "confidence": 0.88,
     "bbox": (50, 300, 100, 370)},

    {"class": "Barbarian", "confidence": 0.32,
     "bbox": (55, 305, 105, 375)},

    {"class": "Goblin", "confidence": 0.91,
     "bbox": (500, 400, 540, 460)},

    {"class": "Archer", "confidence": 0.28,
     "bbox": (100, 400, 140, 470)},

    {"class": "Knight", "confidence": 0.83,
     "bbox": (250, 300, 300, 380)},

    {"class": "Goblin", "confidence": 0.60,
     "bbox": (30, 40, 70, 100)},

    {"class": "Archer", "confidence": 0.79,
     "bbox": (300, 100, 340, 170)},

    {"class": "Giant", "confidence": 0.55,
     "bbox": (420, 230, 460, 290)},

    {"class": "Barbarian", "confidence": 0.94,
     "bbox": (500, 100, 550, 170)},

    {"class": "Knight", "confidence": 0.68,
     "bbox": (150, 120, 200, 200)},

    {"class": "Goblin", "confidence": 0.89,
     "bbox": (12, 22, 52, 82)},

    {"class": "Goblin", "confidence": 0.89,
         "bbox": (92, 22, 52, 82)}
]
valid_inputs = ['1', '2', '3', '4', '5','6', '7','8']
while True:
    print(f"-> Here is a list of all my servises:\n1. All detected objets \n2. Calculate mean confidence score \n3. Delete predictions below confidence threshold \n4. Calculate the area of a specific bounding box \n5. Detect false bounding boxes \n6. Calculate IoU between 2 bounding boxes \n7. See all detections for a specific class\n8. Exit")
    user_input = input("What do you want to do?: (1/2/3/4/5/6/7/8)")

    if user_input not in valid_inputs:
        print("Please enter valid input!")
    
    elif user_input == '8':
        print("Shutting down program")
        break
    elif user_input == '1':
        all_detections = []
        for detection in detections:
            for key, value in detection.items():
                if key == 'class':
                    all_detections.append(value)
        print(f"There are {len(all_detections)} objects detected. which belong to {len(list(set(all_detections)))} classes, namely: {list(set(all_detections))}")

        
    elif user_input == '2':
        sum_of_all_confidence = 0
        no_of_conf = 0
        for detection in detections:
            for key, value in detection.items():
                if key == 'confidence':
                    sum_of_all_confidence += value
                    no_of_conf += 1
        print(f"The mean confidence score for {no_of_conf} detected objects is: {sum_of_all_confidence/ no_of_conf}")

    elif user_input == '3':
        user_threshold = float(input("Enter confidence threshold between 0 and 100: "))
        if user_threshold <= 0 or user_threshold > 100:
            print('Invalid threshold')
        else:
            above_conf_detections = []
            for index, detection in enumerate(detections):
                for key, value in detection.items():
                    if key == 'confidence' and value > (user_threshold/100):
                        above_conf_detections.append(detections[index])

        print('Detections are filtered')
        print(F"New detections: {above_conf_detections}")

    elif user_input == '4':
        all_detections = []
        for detection in detections:
            for key, value in detection.items():
                if key == 'class':
                    all_detections.append(value)
        print(f"There are {len(all_detections)} objects detected. which belong to {len(list(set(all_detections)))} classes, namely: {list(set(all_detections))}")
        user_input_5 = input(f"In which class do you want to calculate the bounding box? select from: ({list(set(all_detections))}): ")
        if user_input_5 not in list(set(all_detections)):
            print('Enter valid category!')
        else:
            all_categorized_detections = []
            for index, detection in enumerate(detections):
                for key, value in detection.items():
                    if key =="class" and detection['class'] == user_input_5:
                        all_categorized_detections.append(detections[index])
            user_input_5_1 = int(input(f"There are {len(all_categorized_detections)} detections of the class {user_input_5}\nSelect a detection (Enter a number between 0 and {len(all_categorized_detections)}): "))
            if user_input_5_1 < 0 or user_input_5_1 > len(all_categorized_detections):
                print('Enter valid number')
            else:
                for index, detection in enumerate(all_categorized_detections):
                    if index == user_input_5_1:
                        for key, value in detection.items():
                            if key == 'bbox':
                                x1, y1, x2, y2 = value
                                width = abs(x1 - x2)
                                height = abs(y1 - y2)
                                area = width * height
                                print(f"You selected the {user_input_5_1}nd bounding box of the class {user_input_5}.")
                                print(f"The coordinates are: x1 = {x1}, y1 = {y1}, x2 = {x2}, y2 = {y2}.")
                                print(f"The area of the selected bounding box is {area}.")
    elif user_input == '5':
        falsy_detections = []
        for index, detection in enumerate(detections):
            for key, value in detection.items():
                if key == 'bbox':
                    x1, y1, x2, y2 = value
                    width = x2 - x1
                    height = y2 - y1
                    if width <= 0 or height <= 0:
                        falsy_detections.append(detections[index])
        if falsy_detections:
            print(f"The falsy bounding boxes are as follows:\n {falsy_detections}")
            user_input_6 = input("What do you want to do with them?\n 1. Leave them alone. Just wanted to see 2. Delete them from my detections!\n Enter responce (1/2): ")
            if user_input_6 not in ['1', '2']:
                print('Enter valid responce!')
            elif user_input_6 == '2':
                for i in falsy_detections:
                    detections.remove(i)
                print('Falsy bounding boxes succesfully removed!')
            else:
                print("Ok. But keep in mind there are detection(s) in your data with false drawn bounding boxes.")
        else:
            print("There are no bounding boxed drawn incorrectly!")
    elif user_input == '6':
        all_detections = []
        for detection in detections:
            for key, value in detection.items():
                if key == 'class':
                    all_detections.append(value)

        print(f"There are {len(all_detections)} objects detected. which belong to {len(list(set(all_detections)))} classes, namely: {list(set(all_detections))}")
        user_input_7_1 = int(input(f"Enter first detection to calculate IoU (a number between 0 and {len(all_detections)}): "))
        user_input_7_2 = int(input(f"Enter second detection to calculate IoU (a number between 0 and {len(all_detections)}): "))
        if user_input_7_1 < 0 or user_input_7_1 > len(all_detections) or user_input_7_2 < 0 or user_input_7_2 > len(all_detections):
            print('Enter valid detection number!')
        else:
            for index, detection in enumerate(detections):
                if index == user_input_7_1:
                    for key, value in detection.items():
                        if key == 'bbox':
                            print()
                            x1_1, y1_1, x2_1, y2_1 = value
                            # print(f"The coordinates for the first detection are: x1 = {x1_1}, y1 = {y1_1}, x2 = {x2_1}, y2 = {y2_1}.")
                            area_1 = abs(x2_1 - x1_1) * abs(y2_1 - y1_1)
                            # print(f"The area for the first detection is {area_1}.")
                if index == user_input_7_2:
                    for key, value in detection.items():
                        if key == 'bbox':
                            x1_2, y1_2, x2_2, y2_2 = value
                            # print(f"The coordinates for the second detection are: x1 = {x1_2}, y1 = {y1_2}, x2 = {x2_2}, y2 = {y2_2}.")
                            area_2 = abs(x2_2 - x1_2) * abs(y2_2 - y1_2)
                            # print(f"The area for the second detection is: {area_2}")
            if x2_1 > x1_2:
                width_of_intersection_area = max(x1_1, x1_2) - min(x2_1, x2_2)
                height_of_intersection_area = max(y1_1, y1_2) - min(y2_1, y2_2)
                intersection_area = width_of_intersection_area * height_of_intersection_area
                union_area = area_1 + area_2 - intersection_area
                IoU = intersection_area / union_area
                print(f"The IoU between the bounding boxes of the 2 selected detections is: {round(IoU, 2)}")
            elif x2_1 == x1_2:
                print("The bounding boxes have an edge in common. Hence IoU is 0.")
            else:
                print("IoU is 0.")
    elif user_input == '7':
        all_detections = []
        for detection in detections:
            for key, value in detection.items():
                if key == 'class':
                    all_detections.append(value)
        
        print(f"There are {len(all_detections)} objects detected. which belong to {len(list(set(all_detections)))} classes, namely: {list(set(all_detections))}")
        user_input_8 = input(f"Which class would you like to observe?: ")
        if user_input_8 not in list(set(all_detections)):
            print("Please enter valid class")
        else:
            wanted_detections = []
            for index, detection in enumerate(detections):
                for key, value in detection.items():
                    if key == 'class' and value == user_input_8:
                        wanted_detections.append(detections[index])
            print(f"These are all the detections with the class {user_input_8}:")
            for ii, wanted in enumerate(wanted_detections):
                for k, y in wanted.items():
                    if k =='class':
                        pass
                    else:
                        print(k, y)
                print()








        
                
        
        







    