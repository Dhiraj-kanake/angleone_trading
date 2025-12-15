import subprocess
import yaml
import os


def load_secrets(file_path='./secrets.yml'):
    """
    Decrypts a SOPS-encrypted YAML file and returns a dictionary of secrets.
    """

    # Ensure the SOPS command is available
    if not os.environ.get('SOPS_BIN'):
        sops_cmd = 'sops'  # Assumes 'sops' is in your PATH
    else:
        sops_cmd = os.environ.get('SOPS_BIN')
    script_dir = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join(script_dir, file_path)

    try:
        # Run the sops command to decrypt the file to standard output
        result = subprocess.run(
            [sops_cmd, '--decrypt', full_path],
            capture_output=True,
            text=True,
            check=True,
            encoding='utf-8'
        )

        # Parse the decrypted YAML content
        decrypted_content = result.stdout
        secrets_data = yaml.safe_load(decrypted_content)
        # print("secrets_data: ", secrets_data)
        # print("decrypted_content: ", decrypted_content)
        return secrets_data

    except FileNotFoundError:
        print(f"Error: The '{sops_cmd}' executable was not found.")
        print("Please ensure SOPS is installed and in your system's PATH.")
        exit(1)
    except subprocess.CalledProcessError as e:
        print(f"Error decrypting file with SOPS: {e.stderr}")
        print("Ensure the user running this script has the correct GPG private key installed.")
        exit(1)
    except Exception as e:
        print(f"An unexpected error occurred during secret loading: {e}")
        exit(1)


# def load_secrets(filename="./secrets.yml"):
#     """
#     Loads configuration from a YAML file.
#     """
#     # Ensure the file exists before trying to open it
#     script_dir = os.path.dirname(os.path.abspath(__file__))
#     full_path = os.path.join(script_dir, filename)
#     if not os.path.exists(full_path):
#         raise FileNotFoundError(f"The secrets file '{full_path}' was not found.")
#
#     with open(full_path, 'r') as file:
#         secrets_data = yaml.safe_load(file)
#     return secrets_data
