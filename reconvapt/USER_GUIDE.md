# RECONVAPT Framework - User Guide

## 🚀 Quick Start

### Installation (Fresh Kali Machine)
```bash
git clone <your-repo-url>
cd reconvapt
chmod +x install.sh
./install.sh
source ~/.bashrc
```

### Run Framework
```bash
python3 reconvapt.py
```

---

## 📋 Main Menu

```
╔══════════════════════════════════════════════════════════════╗
║                    RECONVAPT FRAMEWORK                       ║
╠══════════════════════════════════════════════════════════════╣
║  [1]  Subdomain Enumeration                                  ║
║  [2]  Directory/File Discovery                               ║
║  [3]  Port Scanning                                          ║
║  [4]  Screenshot Capture                                     ║
║  [5]  Vulnerability Scanning                                 ║
║  [6]  Parameter Discovery                                    ║
║  [7]  JavaScript Discovery                                   ║
║  [8]  Technology Detection                                   ║
║  [0]  Exit                                                   ║
╚══════════════════════════════════════════════════════════════╝
```

---

## 🔍 Module Usage Examples

### 1. Subdomain Enumeration
**Find subdomains of a domain**

```bash
Select module: 1
Select tool: 1 (subfinder)
Enter domain: example.com
```

**Output:** List of subdomains
```
www.example.com
api.example.com
mail.example.com
```

**Best Practice:** Use option [5] to run all tools for comprehensive results

---

### 2. Directory Discovery
**Find hidden directories and files**

```bash
Select module: 2
Select tool: 1 (ffuf)
Enter URL: http://example.com
```

**Output:** Found directories
```
/admin
/login
/images
/api
```

**Tips:**
- Use testphp.vulnweb.com for practice
- Results saved to `output/dirs_*`

---

### 3. Port Scanning
**Scan for open ports**

```bash
Select module: 3
Select tool: 1 (nmap)
Enter target: example.com
```

**Output:** Open ports
```
22/tcp   open  ssh
80/tcp   open  http
443/tcp  open  https
```

**Tools:**
- **nmap**: Detailed scan, no root needed
- **naabu**: Fast scan, bypasses some firewalls
- **masscan**: Ultra-fast, requires root

---

### 4. Screenshot Capture
**Capture website screenshots**

#### Single URL:
```bash
Select module: 4
Select tool: 1 (gowitness)
Enter URL: example.com
```

#### Batch Mode (Multiple URLs):
```bash
Select module: 4
Select tool: 2 (Batch Mode)
Enter file path: urls.txt
```

**urls.txt format:**
```
example.com
example.com/login
example.com/admin
```

**Output:** Screenshots saved as `.png` files in `output/screenshot_*`

---

### 5. Vulnerability Scanning
**Find security vulnerabilities**

```bash
Select module: 5
Select tool: 1 (nuclei)
Enter URL: http://example.com
```

**What it finds:**
- Missing security headers
- Known vulnerabilities
- Misconfigurations
- Outdated software

**Tools:**
- **nuclei**: Fast, template-based (critical/high only)
- **nikto**: Web server vulnerabilities
- **sqlmap**: SQL injection testing

**Best target for testing:** testphp.vulnweb.com

---

### 6. Parameter Discovery
**Find hidden GET/POST parameters**

```bash
Select module: 6
Select tool: 1 (arjun)
Enter URL: http://example.com/search.php
```

**Output:** Discovered parameters
```
?id=
?page=
?search=
```

**Tips:**
- Test specific pages, not homepages
- Use ffuf for faster results
- arjun is more accurate but slower

---

### 7. JavaScript Discovery
**Extract JavaScript files and detect JS frameworks**

```bash
Select module: 7
Select tool: 1 (getJS)
Enter URL: http://example.com
```

**Output:**
```
https://example.com/js/app.js
https://cdn.example.com/jquery-3.6.0.min.js
https://example.com/js/analytics.js
```

**Tools:**
- **getJS**: Extracts all .js files
- **httpx**: Detects JS frameworks (React, Vue, jQuery)
- **subjs**: Finds JS files across subdomains

---

### 8. Technology Detection
**Identify web technologies and versions**

```bash
Select module: 8
Select tool: 1 (httpx)
Enter URL: http://example.com
```

**Output:**
```
Nginx 1.19.0
PHP 5.6.40
jQuery 3.6.0
Ubuntu 20.04
```

**Use cases:**
- Find outdated software versions
- Identify potential vulnerabilities
- Understand target infrastructure

---

## 📁 Output Structure

```
reconvapt/
├── output/
│   ├── subdomain_example.com_20251030_123456/
│   │   └── subfinder_results.txt
│   ├── dirs_example.com_20251030_123500/
│   │   └── ffuf_results.csv
│   ├── ports_example.com_20251030_123600/
│   │   └── nmap_results.txt
│   ├── screenshot_example.com_20251030_123700/
│   │   └── example.com.png
│   └── vuln_example.com_20251030_123800/
│       └── nuclei_results.txt
```

All results are timestamped and organized by module.

---

## 🎯 Common Workflows

### Basic Reconnaissance
```
1. Subdomain Enumeration → Find all subdomains
2. Port Scanning → Find open ports
3. Technology Detection → Identify software versions
4. Screenshot Capture → Visual confirmation
```

### Web Application Testing
```
1. Directory Discovery → Find hidden pages
2. Parameter Discovery → Find hidden parameters
3. Vulnerability Scanning → Find security issues
4. JavaScript Discovery → Find sensitive JS files
```

### Full Assessment
```
1. Run all subdomain tools
2. Port scan all discovered subdomains
3. Directory discovery on each subdomain
4. Vulnerability scanning on all endpoints
5. Screenshot all discovered pages
```

---

## ⚙️ Configuration

### Installing Missing Tools
If a tool is not found, framework auto-prompts:
```
[!] subfinder not found
[*] Install now? (y/n): y
[*] Installing subfinder...
[✓] Installed successfully!
```

### Updating Tools
```bash
# Update Go tools
go install -v github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest

# Update system tools
sudo apt update && sudo apt upgrade
```

---

## 🐛 Troubleshooting

### Tool Not Found
```bash
# Add Go tools to PATH
export PATH=$PATH:~/go/bin
echo 'export PATH=$PATH:~/go/bin' >> ~/.bashrc
source ~/.bashrc
```

### Permission Denied
```bash
# Make script executable
chmod +x reconvapt.py

# For masscan (requires root)
sudo python3 reconvapt.py
```

### Slow Scans
- **Nuclei**: Already optimized (critical/high only)
- **Nmap**: Uses top 100 ports (fast)
- **Arjun**: Try ffuf instead (faster)

---

## 📊 Best Practice Test Targets

### Intentionally Vulnerable Sites (Legal to Test):
- **testphp.vulnweb.com** - SQL injection, XSS
- **scanme.nmap.org** - Port scanning
- **httpbin.org** - API testing

### DO NOT Test:
- ❌ Production websites without permission
- ❌ Government websites
- ❌ Financial institutions
- ❌ Any site you don't own or have authorization for

---

## 🔥 Pro Tips

1. **Always start with subdomain enumeration** - More subdomains = more attack surface
2. **Use batch screenshot mode** - Quickly review many pages visually
3. **Combine tools** - Different tools find different results
4. **Save outputs** - All results are timestamped and preserved
5. **Test on vulnerable sites first** - Practice on testphp.vulnweb.com

---

## 📝 Quick Reference

| Module | Best Tool | Speed | Use Case |
|--------|-----------|-------|----------|
| Subdomain | subfinder | Fast | Find all subdomains |
| Directory | ffuf | Fast | Find hidden directories |
| Ports | naabu | Fast | Quick port scan |
| Screenshot | gowitness | Fast | Visual confirmation |
| Vulnerability | nuclei | Medium | Find vulnerabilities |
| Parameters | ffuf | Fast | Find parameters |
| JavaScript | getJS | Fast | Extract JS files |
| Technology | httpx | Fast | Identify tech stack |

---

## 🚀 Example Full Workflow

```bash
# 1. Start framework
python3 reconvapt.py

# 2. Find subdomains
[1] → [5] → example.com

# 3. Scan ports on main domain  
[3] → [1] → example.com

# 4. Find directories
[2] → [1] → http://example.com

# 5. Scan for vulnerabilities
[5] → [1] → http://example.com

# 6. Take screenshots
[4] → [2] → urls.txt (from directory discovery)

# 7. Review results
cd output/
ls -la
```

---

## ✅ Support

- All modules tested and working
- 19 security tools integrated
- One-command installation
- Auto tool installation
- Comprehensive error handling

**Framework Status:** ✅ Production Ready

---

## 📄 License & Legal

**WARNING:** Only test systems you own or have explicit permission to test. Unauthorized testing is illegal.

**Use responsibly for:**
- ✅ Authorized penetration testing
- ✅ Bug bounty programs (with permission)
- ✅ Your own infrastructure
- ✅ Educational purposes (on test sites)

---

**Happy Hunting! 🎯**
