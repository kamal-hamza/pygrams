import os
import glob

def to_camel_case(snake_str):
    components = snake_str.replace("-", "_").split('_')
    return "".join(x.title() for x in components)

def generate_providers():
    resources_dir = os.path.join(os.path.dirname(__file__), "..", "src", "pygrams", "resources")
    out_dir = os.path.join(os.path.dirname(__file__), "..", "src", "pygrams")
    
    providers = [d for d in os.listdir(resources_dir) if os.path.isdir(os.path.join(resources_dir, d))]
    
    for provider in providers:
        provider_dir = os.path.join(resources_dir, provider)
        categories = [d for d in os.listdir(provider_dir) if os.path.isdir(os.path.join(provider_dir, d))]
        
        # Create provider package if it has categories
        if categories:
            out_provider_dir = os.path.join(out_dir, provider)
            os.makedirs(out_provider_dir, exist_ok=True)
            init_file = os.path.join(out_provider_dir, "__init__.py")
            if not os.path.exists(init_file):
                with open(init_file, "w") as f:
                    pass
            
            for category in categories:
                category_dir = os.path.join(provider_dir, category)
                img_files = glob.glob(os.path.join(category_dir, "*.png"))
                
                if not img_files:
                    continue
                    
                out_file = os.path.join(out_provider_dir, f"{category}.py")
                with open(out_file, "w") as f:
                    f.write("import os\n")
                    f.write("from pygrams.core.node import Node\n\n")
                    
                    for img_path in img_files:
                        icon_name = os.path.basename(img_path).replace(".png", "")
                        # e.g. "ec2" -> "Ec2", "api_gateway" -> "ApiGateway"
                        class_name = to_camel_case(icon_name)
                        if class_name.isdigit() or class_name == "":
                            class_name = "Node" + class_name
                        
                        # Fix names that might be reserved or invalid
                        if class_name == "Class":
                            class_name = "ClassNode"
                            
                        f.write(f"class {class_name}(Node):\n")
                        f.write(f"    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:\n")
                        f.write(f"        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', '{provider}', '{category}', '{icon_name}.png'))\n")
                        f.write(f"        super().__init__(id, width, height, icon_path, diagram)\n\n")

if __name__ == "__main__":
    generate_providers()
    print("Successfully generated provider node classes.")
