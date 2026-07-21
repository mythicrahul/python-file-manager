import os, shutil

#function to show all the files in a directory
def show_files():
    path = input('Enter the path of the directory (Leave empty if current): ')

    if path == '':
        path = os.getcwd()

    if not os.path.exists(path):
        print('The path does not exist')
        return
    
    if not os.path.isdir(path):
        print('The path is not a directory')
        return
    
    try:
        files = os.listdir(path)
        if len(files) == 0:
            print('The directory is empty!')

        else:
            print('The files in the directory are:')
            for file in files:
                print(file)

    except PermissionError:
        print('You do not have permission to access this directory!')
        return
    

#function to create files in a directory
def create_files():
    print('What type of file you want to create:')
    print('1. Text file')
    print('2. DAT file')
    print('3. CSV file')
    print('0. Go back to previous menu')

    try:
        ch = int(input('Enter your choice: '))
        if ch == 0:
            return
    except ValueError:
        print('Invalid choice')
        return
    
    filename = input('Enter the name of the file (with extention): ')
    filepath = input('Enter the path of the directory (Leave empty if current): ')

    if filepath == '':
        filepath = os.getcwd()

    if not os.path.exists(filepath):
        print('The path does not exist')
        return
    
    if not os.path.isdir(filepath):
        print('The path is not a directory')
        return
    
    full_path = os.path.join(filepath, filename)

    try:
        if ch == 1:
            with open(full_path, 'w') as f:
                print('File Created Successfully')

        elif ch == 2:
            with open(full_path, 'wb') as f:
                print('File Created Successfully')

        elif ch == 3:
            with open(full_path, 'w', newline='') as f:
                print('File Created Successfully')

        else: print('Invalid choice!')

    except PermissionError:
        print("You don't have permission to create a file in this directory!")


#function to organize files in a directory by moving them to a sub-directory based on their file extensions
def organize_files():
    dir_path = input('Enter the path of the directory (Leave empty if current): ')

    if dir_path == '':
        dir_path = os.getcwd()

    if not os.path.exists(dir_path):
        print('The path does not exist')
        return
    
    if not os.path.isdir(dir_path):
        print('The path is not a directory')
        return
    
    try:
        files = os.listdir(dir_path)
        if len(files) == 0:
            print('The directory is empty!')
            return
        
        for i in files:
            filename, extention = os.path.splitext(i)
            clean_ext = extention[1:]

            target_dir = os.path.join(dir_path, clean_ext)

            if os.path.exists(target_dir):
                shutil.move(os.path.join(dir_path, i), os.path.join(target_dir, i))

            else:
                os.mkdir(target_dir)
                shutil.move(os.path.join(dir_path, i), os.path.join(target_dir, i))
        print('Files organized successfully!')

    except PermissionError:
        print('You do not have permission to access this directory!')
        return
    

#funtion to move files from one directory to another
def move_files():
    source_path = input('Enter the path of source file: ')
    target_dir = input('Enter the path of target directory (Leave blank if current): ')

    if target_dir == '':
        target_dir = os.getcwd()

    if not os.path.exists(source_path):
        print('The source path does not exist')
        return

    if not os.path.exists(target_dir):
        print('The target path does not exist')
        return

    try:
        shutil.move(source_path, target_dir)
        print('File moved successfully!')

    except PermissionError:
        print('You do not have permission to move this file!')
        return


#main menu
operator = True
while operator:
    print('\n')
    print('=' * 100)
    print('\n')
    print('Welcome to the File Manager!')
    print('Please select an option:')
    print('0. Exit')
    print('1. Show files in a directory')
    print('2. Create a file in a directory')
    print('3. Organize files in a directory')
    print('4. Move files from one directory to another')
    print('\n')


    choice = int(input('Enter your choice: '))

    if choice == 0:
        print('Exiting the program')
        print('Bye!')
        operator = False

    elif choice  ==  1:
        show_files()

    elif choice == 2:
        create_files()

    elif choice == 3:
        organize_files()

    elif choice == 4:
        move_files()

    else:
        print('Invalid choice')