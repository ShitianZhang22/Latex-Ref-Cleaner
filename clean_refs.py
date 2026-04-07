import re
import os

########################################
# Load the file ending with .tex in `input` folder.
# Note: the file name can be different, but it must end with .tex.
# If there are multiple .tex files, open the first one found.
input_folder = 'input'
tex_files = [f for f in os.listdir(input_folder) if f.endswith('.tex')]
if not tex_files:
    print("No .tex file found in the input folder.")
    exit(1)
tex_file_path = os.path.join(input_folder, tex_files[0])
with open(tex_file_path, 'r', encoding='utf-8') as file:
    content = file.read()

# print("Original content:")
# print(content)

########################################
# Extract the content within '\cite{...}', '\parencite{...}', and '\textcite{...}'.
cite_pattern = r'\\(cite|parencite|textcite)\{([^}]+)\}'
tex_citations = re.findall(cite_pattern, content)

# Put entries in a set to avoid duplicates
# Keys are split by comma, but there might be whitespace.
unique_citations = set()
for match in tex_citations:
    keys = match[1].split(',')
    for key in keys:
        unique_citations.add(key.strip())

# print("Extracted citations:")
# for citation in unique_citations:
#     print(f"{citation}")
print(f"Total citations found: {len(unique_citations)}")

########################################
# Load the file ending with .bib in `input` folder.
# Note: the file name can be different, but it must end with .bib.
# If there are multiple .bib files, open the first one found.
bib_files = [f for f in os.listdir(input_folder) if f.endswith('.bib')]
if not bib_files:
    print("No .bib file found in the input folder.")
    exit(1)
bib_file_path = os.path.join(input_folder, bib_files[0])
with open(bib_file_path, 'r', encoding='utf-8') as file:
    bib_content = file.read()

# print("Original .bib content:")
# print(bib_content)

########################################
# Create a dictionary to store the citation keys and their corresponding entries from the .bib file.
# Each entry in the .bib file is like: @type{key, ...}.
# The key is the citation key, and the entry is the whole entry including the type and the fields.
bib_entries = {}
entry_pattern = r'@(\w+)\{([^,]+),'
bib_citations = re.findall(entry_pattern, bib_content)
for match in bib_citations:
    entry_type = match[0]
    citation_key = match[1]
    # Extract the whole entry for this citation key
    entry_pattern_full = rf'@{entry_type}\{{{citation_key},(.*?)\n\}}'
    entry_match = re.search(entry_pattern_full, bib_content, re.DOTALL)
    if entry_match:
        bib_entries[citation_key] = f"@{entry_type}{{{citation_key},{entry_match.group(1)}\n}}"

# print("Extracted .bib entries:")
# for key, entry in bib_entries.items():
#     print(f"{key}: {entry}")
print(f"Total .bib entries found: {len(bib_entries)}")

##########################################
# Create a new .bib content that only includes the entries that are cited in the .tex
new_bib_content = ""
for key in unique_citations:
    if key in bib_entries:
        new_bib_content += bib_entries[key] + "\n\n"
    else:
        print(f"Warning: Citation key '{key}' not found in the .bib file.")

# print("New .bib content:")
# print(new_bib_content)

##########################################
# Save the new .bib content to a new file in the `output` folder.

output_folder = 'output'
if not os.path.exists(output_folder):
    os.makedirs(output_folder)
output_bib_file_path = os.path.join(output_folder, 'cleaned_references.bib')
with open(output_bib_file_path, 'w', encoding='utf-8') as file:
    file.write(new_bib_content)