class multipleFunctions():
    def Eligible():
        gender = input("Your Genger: ")
        age = int(input("Your Age: "))
        if(gender == "Male" and age >= 21):
            print("ELIGIBLE")
        elif(gender == "Female" and age >= 18):
            print("ELIGIBLE")
        else:
             print("NOT ELIGIBLE")

    def triangle():
        height = 32
        breadth = 34
        print("Height :", height)
        print("Breadth:", breadth)
        print("Area Formula: (Height*Breadth)/2")
        area = (height * breadth) / 2
        print("Area of Triangle:", area)

        height1 = 2
        height2 = 4
        breadth2 = 4
        print("Height1:", height1)
        print("Height2:", height2)
        print("Breadth:", breadth2)
        print("Perimeter formula: Height1+Height2+Breadth")
        perimeter = height1 + height2 + breadth2
        print("Perimeter of Triangle:", perimeter)

    def Subfields():
        fields = [
            "Machine Learning",
            "Neural Networks",
            "Vision",
            "Robotics",
            "Speech Processing",
            "Natural Language Processing"
        ]
        print("Sub-fields in AI are:")
        for temp in fields:
            print(temp)

    def percentage():
        n1 = int(input("Subject1 = "))
        n2 = int(input("Subject2 = "))
        n3 = int(input("Subject3 = "))
        n4 = int(input("Subject4 = "))
        n5 = int(input("Subject5 = "))
        Total = n1 + n2 + n3 + n4 + n5
        Percentage = Total / 500 * 100
        print("Total :", Total)
        print("Percentage :", Percentage)        