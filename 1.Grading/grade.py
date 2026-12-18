def calculate_grade(mk):
    if mk>90:
        return 'A'
    elif mk>80:
        return 'B'
    elif mk>70:
        return 'B'
    elif mk>60:
        return 'D'
    elif mk > 50:
        return 'E'
    elif mk > 0:
        return 'F'

def main():
    num=int(input("Enter the mark: "))
    print("The Grade is: ",calculate_grade(num))

if __name__ == "__main__":
    main()