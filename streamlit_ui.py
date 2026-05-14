from pathlib import Path
import os
import streamlit as st

st.set_page_config(page_title="CRUD File Manager", layout="centered")

st.title("📂 CRUD Operations - File & Folder Manager")

# ---------------- FUNCTIONS ---------------- #

def get_all_items():
    p = Path(".")
    return list(p.rglob("*"))

def create_file(file_name, content):
    p = Path(file_name)

    if p.exists():
        return "FILE ALREADY EXISTS!"

    with open(file_name, "w") as file:
        file.write(content)

    return "FILE CREATED SUCCESSFULLY!"

def read_file(file_name):
    p = Path(file_name)

    if p.exists():
        with open(file_name, "r") as file:
            return file.read()

    return "FILE NOT FOUND!"

def update_file(file_name, content, mode):
    p = Path(file_name)

    if not p.exists():
        return "FILE DOES NOT EXIST!"

    if mode == "Overwrite":
        with open(file_name, "w") as file:
            file.write(content)

    elif mode == "Append":
        with open(file_name, "a") as file:
            file.write(content)

    return "FILE UPDATED SUCCESSFULLY!"

def delete_file(file_name):
    p = Path(file_name)

    if p.exists():
        os.remove(p)
        return "FILE DELETED!"

    return "FILE NOT FOUND!"

def rename_file(old_name, new_name):
    p = Path(old_name)

    if p.exists():
        p.rename(new_name)
        return "FILE RENAMED!"

    return "FILE NOT FOUND!"

def create_folder(folder_name):
    p = Path(folder_name)

    if p.exists():
        return "FOLDER ALREADY EXISTS!"

    p.mkdir()
    return "FOLDER CREATED!"

def delete_folder(folder_name):
    p = Path(folder_name)

    if p.exists():
        p.rmdir()
        return "FOLDER DELETED!"

    return "FOLDER NOT FOUND!"

# ---------------- SIDEBAR ---------------- #

menu = st.sidebar.selectbox(
    "Choose Operation",
    [
        "View Files & Folders",
        "Create File",
        "Read File",
        "Update File",
        "Delete File",
        "Rename File",
        "Create Folder",
        "Delete Folder"
    ]
)

# ---------------- OPERATIONS ---------------- #

if menu == "View Files & Folders":
    st.subheader("📁 Files & Folders")

    items = get_all_items()

    if items:
        for index, item in enumerate(items):
            st.write(f"{index + 1} - {item}")
    else:
        st.info("No files or folders found.")

# CREATE FILE
elif menu == "Create File":
    st.subheader("📝 Create File")

    file_name = st.text_input("Enter file name")
    content = st.text_area("Enter file content")

    if st.button("Create File"):
        result = create_file(file_name, content)
        st.success(result)

# READ FILE
elif menu == "Read File":
    st.subheader("📖 Read File")

    file_name = st.text_input("Enter file name")

    if st.button("Read File"):
        content = read_file(file_name)
        st.text_area("File Content", content, height=300)

# UPDATE FILE
elif menu == "Update File":
    st.subheader("✏ Update File")

    file_name = st.text_input("Enter file name")

    mode = st.radio(
        "Choose Update Mode",
        ["Overwrite", "Append"]
    )

    content = st.text_area("Enter new content")

    if st.button("Update File"):
        result = update_file(file_name, content, mode)
        st.success(result)

# DELETE FILE
elif menu == "Delete File":
    st.subheader("❌ Delete File")

    file_name = st.text_input("Enter file name")

    if st.button("Delete File"):
        result = delete_file(file_name)
        st.success(result)

# RENAME FILE
elif menu == "Rename File":
    st.subheader("🔄 Rename File")

    old_name = st.text_input("Old file name")
    new_name = st.text_input("New file name")

    if st.button("Rename File"):
        result = rename_file(old_name, new_name)
        st.success(result)

# CREATE FOLDER
elif menu == "Create Folder":
    st.subheader("📁 Create Folder")

    folder_name = st.text_input("Enter folder name")

    if st.button("Create Folder"):
        result = create_folder(folder_name)
        st.success(result)

# DELETE FOLDER
elif menu == "Delete Folder":
    st.subheader("🗑 Delete Folder")

    folder_name = st.text_input("Enter folder name")

    if st.button("Delete Folder"):
        result = delete_folder(folder_name)
        st.success(result)