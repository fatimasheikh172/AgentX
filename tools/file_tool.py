import os

FILES_DIR = "agent_files"
os.makedirs(FILES_DIR , exist_ok=True)

def write_file(filename : str , content : str ) -> str:
    """ File mein content likhta hai.""" 
    try:
        filepath = os .path.join(FILES_DIR , filename)
        with open(filepath , "w" , encoding= "utf-8") as f :
            f.write(content)
        return f"✅ File '{filename}' successfully saved in '{FILES_DIR}/' folder."
    except Exception as ex :
        return f"❌ File Write Error: {str(ex)}"

def read_file (filename :str) -> str :
    """ File ka content parhta hai.""" 
    try:
        filepath = os .path.join(FILES_DIR , filename)
        with open(filepath , "r" , encoding= "utf-8") as f :
            content = f.read()
            return f"✅ File '{filename}' content:\n\n{content}"
    except FileNotFoundError:
        return f"❌ File '{filename}' nahi mili. Pehle likho."
    except Exception as ex:
        return f"❌ File Read Error: {str(ex)}"
    
def list_files() -> str:
    """Saari saved files list karta hai."""
    try:
        files = os.listdir(FILES_DIR)
        if not files:
            return "📂 Koi file nahi hai abhi."
        return "📂 Saved files:\n" + "\n".join(f"  - {f}" for f in files)
    except Exception as ex:
        return f"❌ Error: {str(ex)}"