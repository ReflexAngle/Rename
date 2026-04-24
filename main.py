import pathlib
import os

def main():
    # Get the folder
    #store all files in a list
    # iterate through the list
    # for each file, check if it is a audio file (e.g., .mp3, .wav)
    # if it is the user will input what to remove from the file name
    # it will iterate through the list again and remove the specified text from the file names
    # if the user 00 - infinit it will remove numbers up to the first space
    # the new names will replcae the old names in the folder
    the_names_original = []
    the_names_modified = []

    # gets the folder the user wants to modify the file names in and stores the file names in a list
    folder = input("Enter the folder path: ")
    folder_path = pathlib.Path(folder)
    for items in folder_path.iterdir():
        '''and (items.suffix == ".mp3" or items.suffix == ".wav"):'''
        if items.is_file():
            the_names_original.append(items.name)

    print(the_names_original)

    what_to_remove = input("Enter What To Remove: ")

    # it removes the specified text from the file names and stores the modified names in a new list
    for name in the_names_original:
        if what_to_remove == "00-10":
            space_idx = name.find(" ")
            new_name = name[space_idx:].lstrip() if space_idx != -1 else name
        elif what_to_remove in name:
            new_name = name.replace(what_to_remove, "")
        else:
            new_name = name
        the_names_modified.append(new_name)

    print(the_names_modified)

    # Rename the files in the folder
    for original, modified in zip(the_names_original, the_names_modified):
        if original != modified:
            old_path = os.path.join(folder_path, original)
            new_path = os.path.join(folder_path, modified.strip())
            os.rename(old_path, new_path)


if __name__ == "__main__":
    main()