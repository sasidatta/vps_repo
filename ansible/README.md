# Logic for Security & Monitoring

This directory contains an Ansible setup to secure your Netcup VPS and deploy a monitoring stack.

## Components
1. **System Hardening**: Updates, UFW (Firewall), Fail2Ban.
2. **User Config**: Ensures `dattu` has sudo access.
3. **Monitoring**: Deploys Prometheus (metrics), Node Exporter (system stats), and Grafana (dashboards) via Docker Compose.

## Usage

### Prerequisites
- Ansible installed (`brew install ansible` on Mac).
- SSH access to the VPS.

## Usage

### Prerequisites
- Ansible installed (`brew install ansible` on Mac).
- SSH access to the VPS.
- A `.env` file in the project root with the following variables:
  ```env
  VPS_IP=your_vps_ip
  VPS_USER=your_vps_user
  VPS_PASS=your_vps_password
  ```

### Running the Playbook
Run the helper script from inside the `ansible` folder:

```bash
cd ansible
chmod +x run_ansible.sh
./run_ansible.sh
```

### Accessing Monitoring
- **Grafana**: `http://<VPS_IP>:3000`
    - **User**: `admin`
    - **Password**: `admin` (Change immediately!)
- **Prometheus**: `http://<VPS_IP>:9090`

## Netcup Firewall
To use the Netcup SCP API for upstream firewall rules, you will need to generate API credentials in your Netcup control panel and use them to authenticate. 

*Recommendation*: Log in to [Netcup SCP](https://www.servercontrolpanel.de/) manually to set the initial upstream firewall rules (block all except 22, 80, 443, 3000) as an extra layer of defense.
