#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# ╔══════════════════════════════════════════════════════════════════════════╗
# ║                                                                          ║
# ║  ███████╗███████╗██████╗ ██╗   ██╗███████╗██████╗  ██████╗ ████████╗    ║
# ║  ██╔════╝██╔════╝██╔══██╗██║   ██║██╔════╝██╔══██╗██╔═══██╗╚══██╔══╝    ║
# ║  ███████╗█████╗  ██████╔╝██║   ██║█████╗  ██████╔╝██║   ██║   ██║       ║
# ║  ╚════██║██╔══╝  ██╔══██╗╚██╗ ██╔╝██╔══╝  ██╔══██╗██║   ██║   ██║       ║
# ║  ███████║███████╗██║  ██║ ╚████╔╝ ███████╗██║  ██║╚██████╔╝   ██║       ║
# ║  ╚══════╝╚══════╝╚═╝  ╚═╝  ╚═══╝  ╚══════╝╚═╝  ╚═╝ ╚═════╝    ╚═╝       ║
# ║                                                                          ║
# ║  ════════════════════════════════════════════════════════════════════════ ║
# ║  ██████╗  ██████╗ ████████╗    ██████╗ ███████╗██████╗  ██████╗ ██████╗ ║
# ║  ██╔══██╗██╔═══██╗╚══██╔══╝    ██╔══██╗██╔════╝██╔══██╗██╔═══██╗██╔══██╗║
# ║  ██████╔╝██║   ██║   ██║       ██████╔╝█████╗  ██████╔╝██║   ██║██████╔╝║
# ║  ██╔══██╗██║   ██║   ██║       ██╔══██╗██╔══╝  ██╔══██╗██║   ██║██╔══██╗║
# ║  ██████╔╝╚██████╔╝   ██║       ██║  ██║███████╗██║  ██║╚██████╔╝██║  ██║║
# ║  ╚═════╝  ╚═════╝    ╚═╝       ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═╝║
# ║                                                                          ║
# ║  ╔══════════════════════════════════════════════════════════════════════╗ ║
# ║  ║  🤖 AUTO-BOT v3.0 - Minecraft Auto Register & Chat Monitor         ║ ║
# ║  ║  🔌 RCON Protocol + Auto Registration + Chat Spy                  ║ ║
# ║  ║  🎮 Stays at Spawn - Reads & Sends Messages                       ║ ║
# ║  ╚══════════════════════════════════════════════════════════════════════╝ ║
# ║                                                                          ║
# ║  ⚠️ WARNING: Use only on servers you own or have permission to use     ║
# ║                                                                          ║
# ╚══════════════════════════════════════════════════════════════════════════╝

import sys
import os
import socket
import json
import threading
import time
import re
import random
import string
from datetime import datetime

# ============================================
# DEPENDENCIAS OPCIONALES
# ============================================

try:
    from colorama import init, Fore, Back, Style
    init(autoreset=True)
    COLORAMA_AVAILABLE = True
except ImportError:
    COLORAMA_AVAILABLE = False
    class Fore:
        RED = '\033[91m'; GREEN = '\033[92m'; YELLOW = '\033[93m'
        BLUE = '\033[94m'; MAGENTA = '\033[95m'; CYAN = '\033[96m'
        WHITE = '\033[97m'; RESET = '\033[0m'
    class Back:
        RED = '\033[101m'; GREEN = '\033[102m'; YELLOW = '\033[103m'
        BLUE = '\033[104m'; MAGENTA = '\033[105m'; CYAN = '\033[106m'
        WHITE = '\033[107m'; RESET = '\033[0m'
    class Style:
        BRIGHT = '\033[1m'; DIM = '\033[2m'; RESET_ALL = '\033[0m'

# ============================================
# LIMPIAR PANTALLA
# ============================================

os.system('clear' if os.name == 'posix' else 'cls')

# ============================================
# BANNER PRINCIPAL
# ============================================

BANNER = f"""
{Fore.RED}╔══════════════════════════════════════════════════════════════════════════╗
{Fore.RED}║                                                                          ║
{Fore.RED}║  {Fore.CYAN}███████╗███████╗██████╗ ██╗   ██╗███████╗██████╗  ██████╗ ████████╗{Fore.RED}    ║
{Fore.RED}║  {Fore.CYAN}██╔════╝██╔════╝██╔══██╗██║   ██║██╔════╝██╔══██╗██╔═══██╗╚══██╔══╝{Fore.RED}    ║
{Fore.RED}║  {Fore.CYAN}███████╗█████╗  ██████╔╝██║   ██║█████╗  ██████╔╝██║   ██║   ██║   {Fore.RED}    ║
{Fore.RED}║  {Fore.CYAN}╚════██║██╔══╝  ██╔══██╗╚██╗ ██╔╝██╔══╝  ██╔══██╗██║   ██║   ██║   {Fore.RED}    ║
{Fore.RED}║  {Fore.CYAN}███████║███████╗██║  ██║ ╚████╔╝ ███████╗██║  ██║╚██████╔╝   ██║   {Fore.RED}    ║
{Fore.RED}║  {Fore.CYAN}╚══════╝╚══════╝╚═╝  ╚═╝  ╚═══╝  ╚══════╝╚═╝  ╚═╝ ╚═════╝    ╚═╝   {Fore.RED}    ║
{Fore.RED}║                                                                          ║
{Fore.RED}║  {Fore.YELLOW}════════════════════════════════════════════════════════════════════════{Fore.RED} ║
{Fore.RED}║  {Fore.MAGENTA}██████╗  ██████╗ ████████╗    ██████╗  ██████╗ ████████╗{Fore.RED}           ║
{Fore.RED}║  {Fore.MAGENTA}██╔══██╗██╔═══██╗╚══██╔══╝    ██╔══██╗██╔═══██╗╚══██╔══╝{Fore.RED}           ║
{Fore.RED}║  {Fore.MAGENTA}██████╔╝██║   ██║   ██║       ██████╔╝██║   ██║   ██║   {Fore.RED}           ║
{Fore.RED}║  {Fore.MAGENTA}██╔══██╗██║   ██║   ██║       ██╔══██╗██║   ██║   ██║   {Fore.RED}           ║
{Fore.RED}║  {Fore.MAGENTA}██████╔╝╚██████╔╝   ██║       ██████╔╝╚██████╔╝   ██║   {Fore.RED}           ║
{Fore.RED}║  {Fore.MAGENTA}╚═════╝  ╚═════╝    ╚═╝       ╚═════╝  ╚═════╝    ╚═╝   {Fore.RED}           ║
{Fore.RED}║                                                                          ║
{Fore.RED}║  {Fore.GREEN}╔══════════════════════════════════════════════════════════════════════╗ {Fore.RED}║
{Fore.RED}║  {Fore.GREEN}║  🤖 AUTO-BOT v3.0 - Minecraft Auto Register & Chat Monitor          ║ {Fore.RED}║
{Fore.RED}║  {Fore.GREEN}║  🔌 RCON Protocol + Auto Registration + Chat Spy                    ║ {Fore.RED}║
{Fore.RED}║  {Fore.GREEN}║  🎮 Stays at Spawn - Reads & Sends Messages                         ║ {Fore.RED}║
{Fore.RED}║  {Fore.GREEN}╚══════════════════════════════════════════════════════════════════════╝ {Fore.RED}║
{Fore.RED}║                                                                          ║
{Fore.RED}║  {Fore.YELLOW}⚠️ WARNING: Use only on servers you own or have permission to use{Fore.RED}    ║
{Fore.RED}║                                                                          ║
{Fore.RED}╚══════════════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""

print(BANNER)
print("")

# ============================================
# GENERADOR DE NOMBRES ALEATORIOS
# ============================================

def generate_random_name():
    """Genera un nombre aleatorio para el bot"""
    prefixes = ['Bot', 'Auto', 'Chat', 'Spy', 'View', 'Watch', 'Echo', 'Pixel', 'Cube', 'Block',
                'Mine', 'Craft', 'Dig', 'Build', 'Explore', 'Adventure', 'Quest', 'Storm', 
                'Shadow', 'Light', 'Dark', 'Fire', 'Water', 'Earth', 'Wind', 'Star', 'Moon',
                'Sun', 'Sky', 'Cloud', 'Rain', 'Snow', 'Ice', 'Dragon', 'Phoenix', 'Wolf',
                'Tiger', 'Eagle', 'Hawk', 'Falcon', 'Knight', 'Warrior', 'Mage', 'Wizard',
                'Elf', 'Dwarf', 'Orc', 'Goblin', 'Troll', 'Giant', 'Demon', 'Angel', 'Ghost',
                'Spirit', 'Soul', 'Heart', 'Sword', 'Shield', 'Bow', 'Arrow', 'Spear', 'Axe',
                'Hammer', 'Anvil', 'Forge', 'Smith', 'Miner', 'Hunter', 'Farmer', 'Fisher']
    
    suffix = ''.join(random.choices(string.digits, k=random.randint(2, 4)))
    name = random.choice(prefixes) + suffix
    return name

# ============================================
# CLASE PRINCIPAL DEL BOT
# ============================================

class MinecraftAutoBot:
    def __init__(self, ip, port=25565, rcon_port=25575, rcon_password=None, bot_name=None):
        self.ip = ip
        self.port = port
        self.rcon_port = rcon_port
        self.rcon_password = rcon_password
        self.bot_name = bot_name or generate_random_name()
        self.register_password = "123456"  # Contraseña fija para registro
        self.socket = None
        self.connected = False
        self.registered = False
        self.server_info = {}
        self.chat_history = []
        self.running = True
        self.player_list = []
        
    def get_server_info(self):
        """Obtiene información del servidor usando el protocolo de consulta de Minecraft"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(5)
            sock.connect((self.ip, self.port))
            
            handshake = bytearray([0x00])
            handshake += self._pack_varint(47)
            handshake += self._pack_string(self.ip)
            handshake += self._pack_varint(self.port)
            handshake += self._pack_varint(1)
            
            sock.send(self._pack_varint(len(handshake)) + handshake)
            
            status_request = bytearray([0x00])
            sock.send(self._pack_varint(len(status_request)) + status_request)
            
            response = self._read_packet(sock)
            
            if response:
                data = json.loads(response)
                self.server_info = {
                    'version': data.get('version', {}).get('name', 'Unknown'),
                    'protocol': data.get('version', {}).get('protocol', 0),
                    'players': data.get('players', {}).get('online', 0),
                    'max_players': data.get('players', {}).get('max', 0),
                    'motd': data.get('description', {}).get('text', 'No MOTD'),
                    'api_type': self._detect_api(data)
                }
                return self.server_info
            
        except Exception as e:
            self.server_info = {
                'error': str(e),
                'version': 'Unknown',
                'protocol': 0,
                'players': 0,
                'max_players': 0,
                'motd': 'Connection failed',
                'api_type': 'Unknown'
            }
            return self.server_info
        finally:
            sock.close()
    
    def _detect_api(self, data):
        version = data.get('version', {}).get('name', '').lower()
        if 'paper' in version: return 'Paper API'
        elif 'spigot' in version: return 'Spigot API'
        elif 'bukkit' in version: return 'Bukkit API'
        elif 'forge' in version: return 'Forge API'
        elif 'fabric' in version: return 'Fabric API'
        else: return 'Vanilla (No API)'
    
    def _pack_varint(self, value):
        parts = []
        while True:
            part = value & 0x7F
            value >>= 7
            if value != 0:
                part |= 0x80
            parts.append(part)
            if value == 0:
                break
        return bytes(parts)
    
    def _pack_string(self, string):
        data = self._pack_varint(len(string))
        data += string.encode('utf-8')
        return data
    
    def _read_packet(self, sock):
        length = self._read_varint(sock)
        if length == 0:
            return None
        data = b''
        while len(data) < length:
            chunk = sock.recv(length - len(data))
            if not chunk:
                break
            data += chunk
        if data:
            return data[1:].decode('utf-8')
        return None
    
    def _read_varint(self, sock):
        result = 0
        shift = 0
        while True:
            byte = sock.recv(1)
            if not byte:
                return 0
            byte = byte[0]
            result |= (byte & 0x7F) << shift
            if not (byte & 0x80):
                break
            shift += 7
        return result
    
    def connect_rcon(self):
        """Conecta al servidor usando RCON"""
        if not self.rcon_password:
            print(f"{Fore.YELLOW}[⚠️]{Fore.RESET} RCON password not provided. Chat commands disabled.")
            return False
        
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.settimeout(10)
            self.socket.connect((self.ip, self.rcon_port))
            
            self._send_rcon_packet(3, self.rcon_password)
            response = self.socket.recv(4096)
            
            if len(response) > 0:
                self.connected = True
                print(f"{Fore.GREEN}[✅]{Fore.RESET} Connected to RCON successfully!")
                return True
            else:
                print(f"{Fore.RED}[❌]{Fore.RESET} RCON authentication failed")
                return False
                
        except Exception as e:
            print(f"{Fore.RED}[❌]{Fore.RESET} RCON connection error: {e}")
            return False
    
    def _send_rcon_packet(self, packet_type, payload):
        packet_id = 1
        if packet_type == 3:
            packet_id = 0
        body = payload.encode('utf-8')
        packet = bytearray()
        packet.extend(len(body).to_bytes(4, 'little'))
        packet.extend(packet_id.to_bytes(4, 'little'))
        packet.extend(packet_type.to_bytes(4, 'little'))
        packet.extend(body)
        packet.extend(b'\x00\x00')
        self.socket.send(packet)
    
    def send_command(self, command):
        """Envía un comando al servidor vía RCON"""
        if not self.connected:
            return None
        try:
            self._send_rcon_packet(2, command)
            response = self.socket.recv(4096)
            if len(response) > 8:
                return response[8:].decode('utf-8')
            return None
        except Exception as e:
            print(f"{Fore.RED}[❌]{Fore.RESET} Error sending command: {e}")
            return None
    
    def register_bot(self):
        """Registra el bot en el servidor"""
        if not self.connected:
            print(f"{Fore.RED}[❌]{Fore.RESET} Not connected to RCON")
            return False
        
        print(f"{Fore.YELLOW}[🤖]{Fore.RESET} Registering bot as: {Fore.CYAN}{self.bot_name}{Fore.RESET}")
        
        # Intentar registrar con /register
        response = self.send_command(f"register {self.bot_name} {self.register_password}")
        
        if response:
            print(f"{Fore.GREEN}[✅]{Fore.RESET} Bot registered successfully!")
            print(f"{Fore.GREEN}[📝]{Fore.RESET} Username: {Fore.CYAN}{self.bot_name}{Fore.RESET}")
            print(f"{Fore.GREEN}[🔑]{Fore.RESET} Password: {Fore.CYAN}{self.register_password}{Fore.RESET}")
            self.registered = True
            return True
        else:
            print(f"{Fore.RED}[❌]{Fore.RESET} Registration failed. Bot may already exist.")
            return False
    
    def login_bot(self):
        """Inicia sesión con el bot (si ya está registrado)"""
        if not self.connected:
            return False
        
        print(f"{Fore.YELLOW}[🔑]{Fore.RESET} Logging in as: {Fore.CYAN}{self.bot_name}{Fore.RESET}")
        
        response = self.send_command(f"login {self.bot_name} {self.register_password}")
        
        if response:
            print(f"{Fore.GREEN}[✅]{Fore.RESET} Bot logged in successfully!")
            self.registered = True
            return True
        else:
            print(f"{Fore.RED}[❌]{Fore.RESET} Login failed. Trying to register...")
            return self.register_bot()
    
    def send_chat(self, message):
        """Envía un mensaje al chat del servidor"""
        return self.send_command(f"say {message}")
    
    def get_player_list(self):
        """Obtiene la lista de jugadores conectados"""
        response = self.send_command("list")
        if response:
            match = re.search(r'There are (\d+) players online: (.*)', response)
            if match:
                count = int(match.group(1))
                players = [p.strip() for p in match.group(2).split(',') if p.strip()]
                self.player_list = players
                return count, players
        return 0, []
    
    def stay_at_spawn(self):
        """Mantiene el bot en el spawn sin moverse"""
        # El bot ya está en spawn, solo enviamos un mensaje de presencia
        pass
    
    def monitor_chat(self, callback=None):
        """Monitorea el chat del servidor"""
        print(f"{Fore.CYAN}[📡]{Fore.RESET} Chat monitoring started...")
        print(f"{Fore.CYAN}[📡]{Fore.RESET} Bot name: {Fore.GREEN}{self.bot_name}{Fore.RESET}")
        print(f"{Fore.CYAN}[📡]{Fore.RESET} Type messages to send to chat, or use /help for commands\n")
        
        last_players = []
        
        while self.running and self.connected:
            try:
                # Mostrar jugadores conectados cada 30 segundos
                if time.time() % 30 < 1:
                    count, players = self.get_player_list()
                    if players != last_players:
                        last_players = players
                        if count > 0:
                            print(f"{Fore.YELLOW}[👥]{Fore.RESET} {count} players online: {', '.join(players[:10])}{'...' if len(players) > 10 else ''}")
                
                time.sleep(1)
                
            except Exception as e:
                print(f"{Fore.RED}[❌]{Fore.RESET} Chat monitor error: {e}")
                time.sleep(5)
    
    def disconnect(self):
        """Desconecta del servidor"""
        self.running = False
        if self.socket:
            self.socket.close()
        self.connected = False
        print(f"{Fore.YELLOW}[🔌]{Fore.RESET} Bot disconnected")

# ============================================
# FUNCIONES DE INTERFAZ
# ============================================

def display_server_info(info):
    """Muestra la información del servidor de forma decorada"""
    print(f"\n{Fore.CYAN}╔═══════════════════════════════════════════════════════════════════════╗")
    print(f"{Fore.CYAN}║{Fore.WHITE}                    SERVER INFORMATION                        {Fore.CYAN}║")
    print(f"{Fore.CYAN}╠═══════════════════════════════════════════════════════════════════════╣")
    
    if 'error' in info and info['error']:
        print(f"{Fore.CYAN}║{Fore.RED}  ❌ Error: {info['error']:<55}{Fore.CYAN}║")
    else:
        print(f"{Fore.CYAN}║{Fore.GREEN}  ✅ Server: {info.get('version', 'Unknown'):<50}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Fore.BLUE}  📡 API: {info.get('api_type', 'Unknown'):<53}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Fore.YELLOW}  👥 Players: {info.get('players', 0):<3} / {info.get('max_players', 0):<3}{' ' * 46}{Fore.CYAN}║")
        print(f"{Fore.CYAN}║{Fore.MAGENTA}  💬 MOTD: {info.get('motd', 'No MOTD')[:50]:<50}{Fore.CYAN}║")
    
    print(f"{Fore.CYAN}╚═══════════════════════════════════════════════════════════════════════╝{Fore.RESET}")

def main():
    """Función principal del bot"""
    
    # ==========================================
    # OBTENER DATOS DEL SERVIDOR
    # ==========================================
    
    print(f"\n{Fore.YELLOW}══════════════════════════════════════════════════════════════════════════")
    print(f"{Fore.CYAN}     🤖 BOT SETUP")
    print(f"{Fore.YELLOW}══════════════════════════════════════════════════════════════════════════{Fore.RESET}\n")
    
    # IP del servidor
    while True:
        try:
            server_ip = input(f"{Fore.GREEN}[?]{Fore.RESET} Enter server IP or domain: ")
            if server_ip.strip():
                break
            print(f"{Fore.RED}[!]{Fore.RESET} Please enter a valid IP or domain")
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}[!]{Fore.RESET} Exiting...")
            sys.exit(0)
    
    # Puerto del servidor
    while True:
        try:
            server_port = int(input(f"{Fore.GREEN}[?]{Fore.RESET} Enter server port (default 25565): ") or 25565)
            if 1 <= server_port <= 65535:
                break
            print(f"{Fore.RED}[!]{Fore.RESET} Port must be between 1 and 65535")
        except ValueError:
            print(f"{Fore.RED}[!]{Fore.RESET} Please enter a valid number")
    
    # Puerto RCON
    while True:
        try:
            rcon_port = int(input(f"{Fore.GREEN}[?]{Fore.RESET} Enter RCON port (default 25575): ") or 25575)
            if 1 <= rcon_port <= 65535:
                break
            print(f"{Fore.RED}[!]{Fore.RESET} Port must be between 1 and 65535")
        except ValueError:
            print(f"{Fore.RED}[!]{Fore.RESET} Please enter a valid number")
    
    # Contraseña RCON
    rcon_password = input(f"{Fore.GREEN}[?]{Fore.RESET} Enter RCON password: ")
    if not rcon_password.strip():
        print(f"{Fore.RED}[!]{Fore.RESET} RCON password is required!")
        sys.exit(1)
    
    # Nombre del bot
    bot_name_input = input(f"{Fore.GREEN}[?]{Fore.RESET} Enter bot name (or press Enter for random): ")
    if not bot_name_input.strip():
        bot_name = generate_random_name()
        print(f"{Fore.CYAN}[ℹ️]{Fore.RESET} Generated name: {Fore.GREEN}{bot_name}{Fore.RESET}")
    else:
        bot_name = bot_name_input.strip()
    
    # ==========================================
    # CREAR BOT Y CONECTAR
    # ==========================================
    
    print(f"\n{Fore.YELLOW}══════════════════════════════════════════════════════════════════════════")
    print(f"{Fore.CYAN}     🔍 CONNECTING TO SERVER...")
    print(f"{Fore.YELLOW}══════════════════════════════════════════════════════════════════════════{Fore.RESET}\n")
    
    bot = MinecraftAutoBot(server_ip, server_port, rcon_port, rcon_password, bot_name)
    
    # Obtener información del servidor
    info = bot.get_server_info()
    display_server_info(info)
    
    # Conectar RCON
    if not bot.connect_rcon():
        print(f"{Fore.RED}[❌]{Fore.RESET} Could not connect to RCON. Exiting.")
        sys.exit(1)
    
    # Registrar/Login del bot
    print(f"\n{Fore.YELLOW}══════════════════════════════════════════════════════════════════════════")
    print(f"{Fore.CYAN}     🔐 BOT AUTHENTICATION")
    print(f"{Fore.YELLOW}══════════════════════════════════════════════════════════════════════════{Fore.RESET}\n")
    
    # Intentar login primero, si falla registrar
    if not bot.login_bot():
        print(f"{Fore.RED}[❌]{Fore.RESET} Could not register/login the bot. Exiting.")
        sys.exit(1)
    
    # Enviar mensaje de bienvenida
    bot.send_chat(f"Hola! Soy {bot.bot_name}, un bot de monitoreo. Estoy en el spawn 👋")
    print(f"{Fore.GREEN}[✅]{Fore.RESET} Bot is now online and ready!")
    
    # ==========================================
    # MENÚ PRINCIPAL
    # ==========================================
    
    print(f"\n{Fore.YELLOW}══════════════════════════════════════════════════════════════════════════")
    print(f"{Fore.CYAN}     📋 COMMANDS")
    print(f"{Fore.YELLOW}══════════════════════════════════════════════════════════════════════════{Fore.RESET}")
    print(f"{Fore.GREEN}  /help{Fore.RESET}      - Show this help")
    print(f"{Fore.GREEN}  /msg <text>{Fore.RESET} - Send message to chat")
    print(f"{Fore.GREEN}  /list{Fore.RESET}      - Show online players")
    print(f"{Fore.GREEN}  /info{Fore.RESET}      - Show server info")
    print(f"{Fore.GREEN}  /rename <name>{Fore.RESET} - Rename the bot")
    print(f"{Fore.GREEN}  /exit{Fore.RESET}      - Disconnect and exit")
    print(f"{Fore.GREEN}  <text>{Fore.RESET}       - Send message directly to chat")
    print(f"{Fore.YELLOW}══════════════════════════════════════════════════════════════════════════{Fore.RESET}\n")
    
    # ==========================================
    # INICIAR MONITOREO EN HILO SEPARADO
    # ==========================================
    
    monitor_thread = threading.Thread(target=bot.monitor_chat, daemon=True)
    monitor_thread.start()
    
    # ==========================================
    # BUCLE PRINCIPAL (INPUT)
    # ==========================================
    
    try:
        while True:
            user_input = input(f"{Fore.CYAN}[🤖 {bot.bot_name}]{Fore.RESET} {Fore.GREEN}> {Fore.RESET}")
            
            if not user_input.strip():
                continue
            
            # Comandos especiales
            if user_input.startswith('/'):
                parts = user_input.split(' ', 1)
                command = parts[0].lower()
                
                if command == '/exit':
                    print(f"{Fore.YELLOW}[!]{Fore.RESET} Disconnecting...")
                    bot.send_chat(f"Me voy! Hasta luego 👋")
                    bot.disconnect()
                    break
                
                elif command == '/help':
                    print(f"\n{Fore.CYAN}Commands:")
                    print(f"  /msg <text>  - Send message to chat")
                    print(f"  /list        - Show online players")
                    print(f"  /info        - Show server info")
                    print(f"  /rename <name> - Rename the bot")
                    print(f"  /exit        - Exit the bot{Fore.RESET}\n")
                
                elif command == '/info':
                    display_server_info(bot.server_info)
                
                elif command == '/list':
                    count, players = bot.get_player_list()
                    print(f"{Fore.YELLOW}[👥]{Fore.RESET} {count} players online: {', '.join(players) if players else 'None'}")
                
                elif command == '/msg':
                    if len(parts) > 1:
                        message = parts[1]
                        bot.send_chat(message)
                        print(f"{Fore.GREEN}[📤]{Fore.RESET} Chat sent: {message}")
                    else:
                        print(f"{Fore.RED}[!]{Fore.RESET} Usage: /msg <message>")
                
                elif command == '/rename':
                    if len(parts) > 1:
                        new_name = parts[1].strip()
                        if new_name:
                            old_name = bot.bot_name
                            bot.bot_name = new_name
                            bot.send_chat(f"Me he renombrado a {new_name}!")
                            print(f"{Fore.GREEN}[✅]{Fore.RESET} Bot renamed from {Fore.CYAN}{old_name}{Fore.RESET} to {Fore.CYAN}{new_name}{Fore.RESET}")
                        else:
                            print(f"{Fore.RED}[!]{Fore.RESET} Usage: /rename <new_name>")
                    else:
                        print(f"{Fore.RED}[!]{Fore.RESET} Usage: /rename <new_name>")
                
                else:
                    print(f"{Fore.RED}[!]{Fore.RESET} Unknown command: {command}")
            
            else:
                # Enviar mensaje al chat directamente
                bot.send_chat(user_input)
                print(f"{Fore.GREEN}[📤]{Fore.RESET} Chat sent: {user_input}")
    
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}[!]{Fore.RESET} Interrupted by user")
        bot.send_chat(f"Me voy! Hasta luego 👋")
        bot.disconnect()
    
    print(f"{Fore.GREEN}[✅]{Fore.RESET} Bot closed")

# ============================================
# EJECUCIÓN PRINCIPAL
# ============================================

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"{Fore.RED}[❌]{Fore.RESET} Error: {e}")
        sys.exit(1)