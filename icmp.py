from icmplib import *
from time import sleep
from time import sleep
from pynput import keyboard
from pynput.keyboard import Key


def on_press(key):
    global stop_flag
    if key == Key.ctrl and key == Key.c:
        stop_flag = True


listener = keyboard.Listener(on_press=on_press)
listener.start()

stop_flag = False

def ping(address, interval=1, timeout=2, id=PID):
    print(f'Обмен пакетами с {address} по с 32 байтами данных:\n')

    sock = ICMPv4Socket()
    ttl = 64
    sequence = 0
    received = 0
    lost = 0
    try:
        while True:
            request = ICMPRequest(
                destination=address,
                id=id,
                sequence=sequence,
                payload_size=24,
                ttl = ttl)

            sequence += 1

            try:
                sock.send(request)

                reply = sock.receive(request, timeout)

                print(f'Ответ от {address}: число байт={reply.bytes_received} время={(reply.time - request.time)*1000}мс TTL={ttl}')
                received += 1
                sleep(interval)

            except TimeoutExceeded:
                print('Превышен интервал ожидания для запроса.')
                lost += 1

            if stop_flag:
                break
    except KeyboardInterrupt:
        print(f"Статистика Ping для {address}:")
        print(f"\tПакетов: отправлено = {received+lost}, получено = {received}, потеряно = {lost}")
        print(f"\t({int(lost/(received+lost)*100)}% потерь)")
    

try:
    ping('192.168.1.85')
except KeyboardInterrupt:
    print("END")

