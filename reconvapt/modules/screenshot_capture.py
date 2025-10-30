#!/usr/bin/env python3
"""
RECON VAPT Framework - Screenshot Capture Module
2 reliable tools: gowitness, aquatone
"""

import os
import subprocess
import time
from colorama import Fore, Style
from utils.helpers import create_output_dir, check_tool_installed

class ScreenshotCapture:
    def __init__(self):
        self.tools = {
            "1": {
                "name": "gowitness",
                "description": "Web screenshot utility (Fast & Reliable)",
                "command": "gowitness scan single --url {url} --screenshot-path {output}",
                "install": "go install github.com/sensepost/gowitness@latest"
            }
        }
    
    def show_menu(self):
        """Display tool selection menu"""
        print(f"\n{Fore.YELLOW}╔══════════════════════════════════════════════════════════╗")
        print(f"{Fore.YELLOW}║           SCREENSHOT CAPTURE - Tool Selection            ║")
        print(f"{Fore.YELLOW}╚══════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
        
        for key, tool in self.tools.items():
            print(f"{Fore.CYAN}[{key}]{Fore.WHITE} {tool['name']:<40} - {tool['description']}")
        
        print(f"{Fore.GREEN}[2] Batch Mode   - Screenshot multiple URLs from file{Style.RESET_ALL}")
        print(f"{Fore.RED}[0] Back to Main Menu{Style.RESET_ALL}")
    
    def install_tool(self, tool_info):
        """Install missing tool"""
        print(f"{Fore.YELLOW}[!] {tool_info['name']} is not installed")
        print(f"{Fore.CYAN}[*] Install command: {tool_info['install']}{Style.RESET_ALL}")
        
        choice = input(f"{Fore.WHITE}Install now? (y/n): {Style.RESET_ALL}").strip().lower()
        if choice != 'y':
            return False
        
        print(f"{Fore.CYAN}[*] Installing {tool_info['name']}...{Style.RESET_ALL}")
        
        try:
            env = os.environ.copy()
            go_bin = os.path.expanduser("~/go/bin")
            env['PATH'] = f"{go_bin}:{env.get('PATH', '')}"
            env['GOPATH'] = env.get('GOPATH', os.path.expanduser("~/go"))
            
            # Show installation output for debugging
            process = subprocess.run(tool_info['install'], shell=True, 
                                   text=True, timeout=300, env=env)
            
            if process.returncode == 0:
                print(f"{Fore.GREEN}[✓] Installed successfully!{Style.RESET_ALL}")
                print(f"{Fore.YELLOW}[*] Verifying installation...{Style.RESET_ALL}")
                
                # Verify tool is now available
                time.sleep(1)
                if check_tool_installed(tool_info['name']):
                    print(f"{Fore.GREEN}[✓] {tool_info['name']} is ready to use{Style.RESET_ALL}")
                    return True
                else:
                    print(f"{Fore.YELLOW}[!] Installation completed but tool not found in PATH")
                    print(f"{Fore.YELLOW}[*] Try: export PATH=$PATH:~/go/bin{Style.RESET_ALL}")
                    return False
            else:
                print(f"{Fore.RED}[!] Installation failed with exit code {process.returncode}{Style.RESET_ALL}")
                print(f"{Fore.YELLOW}[*] Tip: The aquatone project may be deprecated.")
                print(f"{Fore.YELLOW}[*] Use gowitness instead - it's actively maintained{Style.RESET_ALL}")
                return False
        except Exception as e:
            print(f"{Fore.RED}[!] Error: {str(e)}{Style.RESET_ALL}")
            return False
    
    def run_tool(self, tool_info, url, output_dir):
        """Execute selected tool"""
        print(f"\n{Fore.CYAN}[*] Running {tool_info['name']} on {url}...{Style.RESET_ALL}")
        
        # Build command based on tool
        if tool_info['name'] == 'gowitness':
            # gowitness needs the output directory to exist
            os.makedirs(output_dir, exist_ok=True)
            command = f"gowitness scan single --url {url} --screenshot-path {output_dir}"
        elif tool_info['name'] == 'aquatone':
            command = f"echo '{url}' | aquatone -out {output_dir}"
        else:
            command = tool_info['command'].format(url=url, output=output_dir)
        
        tool_check = check_tool_installed(tool_info['name'])
        if isinstance(tool_check, str):
            command = command.replace(tool_info['name'], tool_check)
        
        start_time = time.time()
        
        try:
            # Run without capture_output to show live output
            process = subprocess.run(command, shell=True, timeout=300)
            elapsed = round(time.time() - start_time, 2)
            
            if process.returncode == 0:
                print(f"{Fore.GREEN}[✓] Completed in {elapsed}s{Style.RESET_ALL}")
                print(f"{Fore.GREEN}[✓] Screenshots saved to: {output_dir}{Style.RESET_ALL}")
                
                # List captured files
                try:
                    files = os.listdir(output_dir)
                    if files:
                        print(f"\n{Fore.CYAN}[*] Captured files:{Style.RESET_ALL}")
                        for f in sorted(files):
                            if f.endswith(('.png', '.jpg', '.jpeg', '.html')):
                                print(f"  {Fore.GREEN}→{Style.RESET_ALL} {f}")
                except:
                    pass
                
                return True
            else:
                print(f"{Fore.RED}[!] Tool failed with exit code {process.returncode}{Style.RESET_ALL}")
                print(f"{Fore.YELLOW}[*] Tip: Check if URL is accessible and tool is properly installed{Style.RESET_ALL}")
                return False
        except subprocess.TimeoutExpired:
            print(f"{Fore.RED}[!] Tool timed out after 300s{Style.RESET_ALL}")
            return False
        except Exception as e:
            print(f"{Fore.RED}[!] Error: {str(e)}{Style.RESET_ALL}")
            return False
    
    def run_batch_mode(self, tool_choice):
        """Batch screenshot mode - multiple URLs from file"""
        print(f"\n{Fore.CYAN}╔══════════════════════════════════════════════════════════╗")
        print(f"{Fore.CYAN}║                    BATCH SCREENSHOT MODE                  ║")
        print(f"{Fore.CYAN}╚══════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
        
        # Get file path
        file_path = input(f"\n{Fore.WHITE}Enter file path with URLs (one per line): {Style.RESET_ALL}").strip()
        
        if not os.path.exists(file_path):
            print(f"{Fore.RED}[!] File not found: {file_path}{Style.RESET_ALL}")
            return
        
        # Read URLs from file
        try:
            with open(file_path, 'r') as f:
                urls = [line.strip() for line in f if line.strip()]
        except Exception as e:
            print(f"{Fore.RED}[!] Error reading file: {str(e)}{Style.RESET_ALL}")
            return
        
        if not urls:
            print(f"{Fore.RED}[!] No URLs found in file{Style.RESET_ALL}")
            return
        
        print(f"{Fore.GREEN}[✓] Found {len(urls)} URLs{Style.RESET_ALL}")
        
        # Create output directory
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        output_dir = create_output_dir(f"screenshot_batch_{timestamp}")
        print(f"{Fore.CYAN}[*] Output directory: {output_dir}{Style.RESET_ALL}")
        
        # Get tool info
        tool_info = self.tools[tool_choice]
        
        # Check if tool is installed
        if not check_tool_installed(tool_info['name']):
            if not self.install_tool(tool_info):
                return
        
        # Use gowitness file mode for batch processing
        if tool_info['name'] == 'gowitness':
            # Create temporary URL file with http:// prefix
            temp_file = os.path.join(output_dir, 'urls.txt')
            with open(temp_file, 'w') as f:
                for url in urls:
                    if not url.startswith(('http://', 'https://')):
                        url = 'http://' + url
                    f.write(url + '\n')
            
            print(f"\n{Fore.CYAN}[*] Running gowitness in batch mode...{Style.RESET_ALL}")
            command = f"gowitness scan file --file {temp_file} --screenshot-path {output_dir}"
            
        else:
            print(f"{Fore.RED}[!] Unsupported tool for batch mode{Style.RESET_ALL}")
            return
        
        # Execute batch command
        start_time = time.time()
        
        try:
            process = subprocess.run(command, shell=True, timeout=600)  # 10 min timeout for batch
            elapsed = round(time.time() - start_time, 2)
            
            if process.returncode == 0:
                print(f"{Fore.GREEN}[✓] Batch processing completed in {elapsed}s{Style.RESET_ALL}")
                print(f"{Fore.GREEN}[✓] Screenshots saved to: {output_dir}{Style.RESET_ALL}")
                
                # Count captured screenshots
                try:
                    files = [f for f in os.listdir(output_dir) if f.endswith(('.png', '.jpg', '.jpeg'))]
                    if files:
                        print(f"\n{Fore.GREEN}[✓] Captured {len(files)} screenshots:{Style.RESET_ALL}")
                        for f in sorted(files)[:10]:  # Show first 10
                            print(f"  {Fore.GREEN}→{Style.RESET_ALL} {f}")
                        if len(files) > 10:
                            print(f"  {Fore.YELLOW}... and {len(files)-10} more{Style.RESET_ALL}")
                except:
                    pass
            else:
                print(f"{Fore.RED}[!] Batch processing failed{Style.RESET_ALL}")
        
        except subprocess.TimeoutExpired:
            print(f"{Fore.RED}[!] Batch processing timed out{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}[!] Error: {str(e)}{Style.RESET_ALL}")
    
    def run(self):
        """Main module execution"""
        while True:
            self.show_menu()
            choice = input(f"\n{Fore.WHITE}Select option [0-2]: {Style.RESET_ALL}").strip()
            
            if choice == '0':
                break
            
            # Batch mode
            if choice == '2':
                self.run_batch_mode('1')  # Always use gowitness for batch
                input(f"\n{Fore.YELLOW}Press Enter to continue...{Style.RESET_ALL}")
                continue
            
            # Single URL mode
            if choice not in ['1']:
                print(f"{Fore.RED}[!] Invalid choice{Style.RESET_ALL}")
                continue
            
            url = input(f"{Fore.WHITE}Enter target URL: {Style.RESET_ALL}").strip()
            if not url.startswith(('http://', 'https://')):
                url = 'http://' + url
            
            domain = url.replace('http://', '').replace('https://', '').split('/')[0]
            output_dir = create_output_dir(f"screenshot_{domain}")
            print(f"{Fore.CYAN}[*] Output directory: {output_dir}{Style.RESET_ALL}")
            
            tool_info = self.tools[choice]
            if not check_tool_installed(tool_info['name']):
                if not self.install_tool(tool_info):
                    continue
            
            self.run_tool(tool_info, url, output_dir)
            input(f"\n{Fore.YELLOW}Press Enter to continue...{Style.RESET_ALL}")

if __name__ == "__main__":
    module = ScreenshotCapture()
    module.run()
