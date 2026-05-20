import pathlib,os,time

file_name=input("enter file name: ")+".txt"

def create_file(file_name):
    try:
        with open(file_name,"x") as f:
            pass
        print(f"file {file_name} successfully created")
    except FileExistsError:
        print(f"Already {file_name} exists")

def view_note():
    with open(file_name,"r") as f:
        file_content=f.read()
    if file_content:
        print("\n-- Note --\n",file_content)
    else:
        print("File is empty")
        
def clear_note():
    with open(file_name,"w") as f:
        f.write("")
    print("File content cleared successfully !")
    
def add_note():
    cont=input("text to store:")
    with open(file_name,"a") as f:
        f.write(cont+'\n')
    print("Text added successfully")
    
create_file(file_name)    

#Operation menu
while True:
    print("\n--- Operation menu ---\n1, Add note\n2, View note\n3, Clear note\n4, Exit\n\n")
    
    try:
        chs=int(input("Enter choice:"))
        if chs==1:
            add_note()
        elif chs==2:
            view_note()
        elif chs==3:
            clear_note()
        elif chs==4:
            print("Exiting...")
            break
        else:
            print("please enter valid choice")
    except ValueError:
        print("Enter number only as choice")
    
        