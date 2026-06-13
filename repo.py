#INPUT
suma = 0
contador = 0
text_note = ""

#PROCESS
print ("Enter the student grade, type: 'done' to end")
while text_note.lower() != "done":
    text_note = input("Enter the student grade: ")
    if text_note.lower() != "done":
        try:
            note = float(text_note)
            suma += note
            contador +=1 
        except ValueError:
            print ("Please enter a valid digit or if yo want to finish, type 'done'")
        
    else:
        print("Your status is: ")

if contador > 0:
    average = suma / contador
    print (f"The average is: {average:.2f}")

if average >= 7.0:
    print("Congratulations, you have passed!")
elif average <7.0:
    print("You have failed.")

#OUTPUT 
else:
    print("Thanks for use our program :)")


