import json
import socket
import subprocess
import sys
import uuid


def run_in_console(commands, env):
    token = uuid.uuid4().hex
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind(('127.0.0.1', 0))
        server.listen(1)
        server.settimeout(30)
        port = server.getsockname()[1]
        subprocess.Popen(
            [commands[0][0], __file__, str(port), token],
            env=env, creationflags=subprocess.CREATE_NEW_CONSOLE,
        )
        try:
            connection, _ = server.accept()
        except socket.timeout as error:
            raise RuntimeError('控制台启动超时') from error
        with connection, connection.makefile('rwb') as stream:
            connection.settimeout(30)
            if stream.readline().decode('ascii').strip() != token:
                raise RuntimeError('控制台连接验证失败')
            connection.settimeout(None)
            stream.write((json.dumps(commands) + '\n').encode('utf-8'))
            stream.flush()
            response = stream.readline()
            if not response:
                raise RuntimeError('控制台在任务完成前关闭')
            result = json.loads(response.decode('utf-8'))
            if 'error' in result:
                raise RuntimeError(result['error'])
            return result['returncode']


def main():
    port, token = int(sys.argv[1]), sys.argv[2]
    with socket.create_connection(('127.0.0.1', port), timeout=30) as connection:
        connection.settimeout(None)
        with connection.makefile('rwb') as stream:
            stream.write((token + '\n').encode('ascii'))
            stream.flush()
            commands = json.loads(stream.readline().decode('utf-8'))
            try:
                returncode = 0
                for command in commands:
                    returncode = subprocess.call(command)
                    if returncode:
                        break
                result = {'returncode': returncode}
            except OSError as error:
                result = {'error': str(error)}
                print('Failed to run command: {}'.format(error), file=sys.stderr)
            stream.write((json.dumps(result) + '\n').encode('utf-8'))
            stream.flush()


if __name__ == '__main__':
    main()
