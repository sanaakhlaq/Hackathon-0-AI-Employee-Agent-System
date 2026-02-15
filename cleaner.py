import os
import shutil
from pathlib import Path

def clean_project_structure():
    """
    Cleans up the project structure by:
    1. Moving ai_agent.py from Desktop to project root
    2. Flattening nested AI_Employee_Final folder in Done/
    3. Removing duplicate .obsidian folders
    4. Ensuring required folders exist and are clean
    """
    
    # Define paths
    desktop_path = Path.home() / "Desktop"
    project_root = Path.cwd()
    done_folder = project_root / "Done"
    nested_folder = done_folder / "AI_Employee_Final"
    obsidian_root = project_root / ".obsidian"
    
    print("Starting project structure cleanup...")
    
    # 1. Move ai_agent.py from Desktop to project root
    desktop_script = desktop_path / "ai_agent.py"
    target_script = project_root / "ai_agent.py"
    
    if desktop_script.exists():
        print(f"Moving {desktop_script} to {project_root}")
        shutil.move(str(desktop_script), str(target_script))
        print("✓ Moved ai_agent.py to project root")
    elif target_script.exists():
        print("✓ ai_agent.py already exists in project root")
    else:
        print("⚠ ai_agent.py not found on Desktop or in project root")
    
    # 2. Flatten nested AI_Employee_Final folder in Done/
    if nested_folder.exists() and nested_folder.is_dir():
        print(f"Flattening nested folder: {nested_folder}")
        
        # Move all files from nested folder to parent
        for item in nested_folder.iterdir():
            target_path = project_root / item.name
            
            if target_path.exists():
                # Handle conflicts by keeping the newer file or appending numbers
                print(f"⚠ Conflict detected: {target_path.name} already exists in root")
                # For now, we'll skip conflicts - could implement more sophisticated handling
                continue
                
            print(f"Moving {item} to project root")
            if item.is_dir():
                shutil.move(str(item), str(project_root))
            else:
                shutil.move(str(item), str(target_path))
        
        # Remove the now-empty nested folder
        print(f"Removing empty nested folder: {nested_folder}")
        nested_folder.rmdir()
        print("✓ Flattened nested AI_Employee_Final folder")
    else:
        print("✓ No nested AI_Employee_Final folder to flatten")
    
    # 3. Remove duplicate .obsidian folders (all except the root one)
    print("Searching for duplicate .obsidian folders...")
    for root, dirs, files in os.walk(project_root):
        for d in dirs:
            if d == ".obsidian":
                dir_path = Path(root) / d
                # Skip the root .obsidian folder
                if dir_path != obsidian_root:
                    print(f"Removing duplicate .obsidian folder: {dir_path}")
                    shutil.rmtree(dir_path)
                    print(f"✓ Removed {dir_path}")
    
    # 4. Ensure required folders exist and are clean
    required_folders = ["Inbox", "Needs_Action", "Done", "Logs"]
    for folder_name in required_folders:
        folder_path = project_root / folder_name
        if not folder_path.exists():
            print(f"Creating required folder: {folder_path}")
            folder_path.mkdir(exist_ok=True)
            print(f"✓ Created {folder_name} folder")
        else:
            print(f"✓ {folder_name} folder exists")
    
    print("\\nProject structure cleanup completed!")

if __name__ == "__main__":
    clean_project_structure()