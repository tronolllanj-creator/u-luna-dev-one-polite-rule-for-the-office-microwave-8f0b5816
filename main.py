import os

TEXT = "Please retrieve your orphaned Tupperware before it achieves citizenship and starts paying rent, thank you."


def main():
    # Get output directory from environment or default to /output
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Build content with a single newline
    content = ''.join([TEXT, chr(10)])
    
    # Validate content according to rules
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Content validation failed")
        
    # Create main output directory
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    
    # Write entry.txt
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best-effort write to /output/entry.txt if out_dir differs
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    # Print output path and character count
    print(f"{out_path} {len(content)}")


if __name__ == "__main__":
    main()
