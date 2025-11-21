import os

def build_footer():
    footer_path = 'footer.html'
    files_to_update = ['index.html', 'about.html', 'projects.html', 'contact.html']
    
    if not os.path.exists(footer_path):
        print(f"Error: {footer_path} not found.")
        return

    with open(footer_path, 'r') as f:
        footer_content = f.read()

    for file_name in files_to_update:
        if not os.path.exists(file_name):
            print(f"Warning: {file_name} not found. Skipping.")
            continue

        with open(file_name, 'r') as f:
            content = f.read()

        start_marker = '<!-- FOOTER_START -->'
        end_marker = '<!-- FOOTER_END -->'

        start_index = content.find(start_marker)
        end_index = content.find(end_marker)

        if start_index != -1 and end_index != -1:
            new_content = (
                content[:start_index + len(start_marker)] +
                '\n' + footer_content + '\n' +
                content[end_index:]
            )
            
            with open(file_name, 'w') as f:
                f.write(new_content)
            print(f"Updated {file_name}")
        else:
            print(f"Warning: Markers not found in {file_name}")

if __name__ == "__main__":
    build_footer()
