from utils.config import PATHS

def export_save():
    print(f"Export save files to: {PATHS['output']}")

    with open(PATHS['path_gm'], 'rb') as f:
        gm_data = f.read()
    with open(PATHS['path_ll'], 'rb') as f:
        ll_data = f.read()
    
    with open(PATHS['output'] / 'CCGameManager.dat', 'wb') as f:
        f.write(gm_data)
    with open(PATHS['output'] / 'CCLocalLevels.dat', 'wb') as f:
        f.write(ll_data)

def import_save():
    path = input("Enter the path to your save files (folder containing CCGameManager.dat and CCLocalLevels.dat): ")

    gm_path = path / 'CCGameManager.dat'
    ll_path = path / 'CCLocalLevels.dat'

    if not gm_path.exists() or not ll_path.exists():
        print("Error: Save files not found in the specified path.")
        return
    
    with open(gm_path, 'rb') as f:
        gm_data = f.read()
    with open(ll_path, 'rb') as f:
        ll_data = f.read()

    with open(PATHS['path_gm'], 'wb') as f:
        f.write(gm_data)
    with open(PATHS['path_ll'], 'wb') as f:
        f.write(ll_data)

