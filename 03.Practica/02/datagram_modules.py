import redis                            # https://redis-py.readthedocs.io/en/stable/
from contextlib import contextmanager   # Para crear un administrador de contexto para la conexión Redis
from typing import Dict, Any, Optional, Generator, Type # Para anotaciones de tipos
import json                             # Para serialización y deserialización con JSON

class MPDU:                             # Message Protocol Data Unit - se pasa entre procesos
    '''
    Clase MPDU (Message Protocol Data Unit) que representa una unidad de datos de protocolo 
    de mensaje.
    Esta clase proporciona una estructura para encapsular la cabecera y 
    los datos de servicio de un mensaje, así como métodos para serializar 
    y deserializar el objeto a y desde JSON.

    Atributos:
        hdr (str): Cabecera del mensaje, utilizada por el receptor.
        sdu (str): Unidad de datos de servicio, utilizada por la aplicación.

    Métodos:
        __init__(hdr: str = "data", sdu: str = ""):
            Constructor que inicializa los atributos hdr y sdu.
        hdr:
            Propiedad para obtener o establecer la cabecera del mensaje.
        sdu:
            Propiedad para obtener o establecer los datos de servicio.
        __str__() -> str:
            Representación en cadena del objeto MPDU.
        to_json() -> str:
            Serializa el objeto MPDU a una cadena JSON.
        from_json(serialized_obj: str) -> "MPDU":
            Método estático que deserializa un objeto MPDU desde una cadena JSON.
    '''
    def __init__(self, hdr: str = "data", sdu: str = ""): # Constructor que inicializa los atributos hdr y sdu.
        self._hdr = hdr   # header -  para el receptor
        self._sdu = sdu   # Service Data Unit  - para la aplicación

    @property
    def hdr(self) -> str: # obtener la cabecera del mensaje.
        return self._hdr

    @hdr.setter           # establecer la cabecera del mensaje.
    def hdr(self, value: str) -> None:
        self._hdr = value

    @property             # obtener los datos de servicio.
    def sdu(self) -> str:
        return self._sdu

    @sdu.setter           # establecer los datos de servicio.
    def sdu(self, value: str) -> None:
        self._sdu = value

    def __str__(self) -> str: 
        '''Devuelve una representación en cadena del objeto MPDU, 
           mostrando la cabecera y los datos de servicio.'''
        return f"(Header: <{self._hdr}>, Data: <{self._sdu}>)"

    def to_json(self) -> str: 
        """Serializar el objeto MPDU a una cadena JSON.
            Returns: str: Cadena JSON que representa el objeto MPDU."""
        return json.dumps({"hdr": self._hdr, "sdu": self._sdu})

    @staticmethod
    def from_json(serialized_obj: str) -> "MPDU":
        """Deserializar un objeto MPDU desde una cadena JSON.
            Args:    serialized_obj (str): Cadena JSON que representa un objeto MPDU.
            Returns: MPDU: Objeto MPDU deserializado."""
        data = json.loads(serialized_obj)
        return MPDU(hdr=data["hdr"], sdu=data["sdu"])


class Datagrama: # Manejo  de comunicación
    '''
    Clase para manejar la comunicación con Redis utilizando datagramas.

    Esta clase proporciona métodos para enviar y recibir mensajes serializados
    como JSON a través de listas en Redis. También incluye un administrador de
    contexto para manejar conexiones Redis de manera segura.

    Atributos:
        _redis_params (Dict[str, Any]): Parámetros de configuración para la conexión Redis.

    Métodos:
        redis_connection() -> Generator[redis.Redis, Any, Any]:
            Context manager para establecer y cerrar conexiones con Redis.

        send_to(clave: str, mpdu: MPDU) -> None:
            Envía un MPDU serializado como JSON a una lista en Redis.

        receive_from_multiple(claves: list[str], timeout: int = 0) -> tuple[Optional[str], Optional[MPDU]]:

        receive_from(clave: str, timeout: int = 0) -> Optional[MPDU]:

        cant_cola(cola: str) -> int:
    '''
    def __init__(self,host:str="localhost", port: int=6379, dr:bool=True):

        self._redis_params: Dict[str, Any] = {
            'host': host,
            'port': port,
            'decode_responses': dr
    }

    @contextmanager # Para crear un administrador de contexto para la conexión Redis
    def redis_connection(self) -> Generator[redis.Redis, Any, Any]:
        """Context manager para conexión Redis."""
        # https://redis.io/docs/latest/develop/clients/redis-py/connect/
        connection: redis.Redis = redis.Redis(**self._redis_params)      # Crea una conexión Redis utilizando los parámetros de configuración proporcionados.        
        try:
            yield connection   # Permite usar la conexión dentro del bloque `with` y luego se cierra automáticamente al salir del bloque.
        finally:
            connection.close() # Cierra la conexión Redis al salir del bloque `with`, asegurando que los recursos se liberen adecuadamente.

    def send_to(self, clave: str, mpdu: MPDU) -> None:
        """Enviar un MPDU serializado como JSON a una lista en Redis.
            Args:
                clave (str): Clave de la lista en Redis a la que se enviará el mensaje.
                mpdu (MPDU): Objeto MPDU que se desea enviar.
            Returns:
                None: Este método no devuelve ningún valor."""
        with self.redis_connection() as r:
            r.rpush(clave, mpdu.to_json())  # Usar JSON

    def receive_from(self, clave: str,timeout:int=0) -> Optional[MPDU]:
        """
        Bloquea hasta recibir un MPDU serializado como JSON desde la lista
        identificada por la clave.
        Args:
            clave (str): Clave de la lista en Redis desde la que se recibirá el mensaje.
            timeout (int): Tiempo máximo en segundos para bloquear esperando un mensaje. 
                           Si es 0, bloqueará indefinidamente.
        Returns:
            Optional[MPDU]: El MPDU deserializado si se recibe un mensaje, 
            o None si se alcanza el tiempo de espera sin recibir un mensaje."""
        with self.redis_connection() as r:
            result = r.blpop(clave,timeout)
        if result is not None:
            _, serialized_mpdu = result           # type: ignore      
            res= MPDU.from_json(serialized_mpdu)
        else:
            res=None
        return res                                
    
    def receive_from_multiple(self, claves: list[str],timeout:int=0) -> tuple[Optional[str], Optional[MPDU]]:
        """
        Bloquea hasta recibir un MPDU serializado como JSON desde cualquiera de las listas
        identificadas por las claves proporcionadas.
        Args:
            claves (list[str]): Lista de claves de las listas en Redis desde las que se recibirá el mensaje.
            timeout (int): Tiempo máximo en segundos para bloquear esperando un mensaje. 
                           Si es 0, bloqueará indefinidamente.
        Returns:
            tuple[Optional[str], Optional[MPDU]]: Una tupla que contiene la clave de la lista 
            desde la que se recibió el mensaje y el MPDU deserializado.
            Si se alcanza el tiempo de espera sin recibir un mensaje, devuelve (None, None).         """
        with self.redis_connection() as r:
            result = r.blpop(claves, timeout=timeout)
        if result is not None:
            lista_origen, serialized_mpdu = result   # type: ignore
            m_pdu = MPDU.from_json(serialized_mpdu)
            return lista_origen, m_pdu
        return None, None
    
    def cant_cola(self, cola: str) -> int:
        """
        Devuelve la cantidad de elementos en la lista de Redis identificada por la clave.
        Args:
            cola (str): Clave de la lista en Redis de la que se desea obtener la 
            cantidad de elementos.
        Returns:
            int: Cantidad de elementos en la lista de Redis."""        
        with self.redis_connection() as r:
            return r.llen(cola)                    # type: ignore

class Mutex:     # Exclusión mutua ...
    """
    Clase Mutex para implementar un mecanismo de exclusión mutua distribuida utilizando Redis.

    Esta clase utiliza una lista en Redis como cola de tokens para implementar
    un mecanismo de exclusión mutua distribuido. Permite que solo un proceso
    acceda a una sección crítica a la vez.

    Atributos:
        _redis_params (Dict[str, Any]): Parámetros de configuración para la conexión Redis.
        _mutex (str): Clave en Redis que identifica el mutex.
        _mutexQ (str): Clave en Redis que identifica la cola de tokens del mutex.

    Métodos:
        redis_connection() -> Generator[redis.Redis, Any, Any]:
            Context manager para establecer y cerrar conexiones con Redis.

        __init__(host: str = "localhost", port: int = 6379, dr: bool = True, id: str = "Mutex"):
            Constructor que inicializa el mutex en Redis.

        __enter__() -> None:
            Método para adquirir el mutex al entrar en un bloque `with`.

        __exit__(exc_type, exc_value, traceback) -> Optional[bool]:
            Método para liberar el mutex al salir de un bloque `with`.

        remove() -> None:
            Elimina el mutex y su cola de tokens de Redis.
    """
    @contextmanager
    def redis_connection(self) -> Generator[redis.Redis, Any, Any]:
        """ Context manager para conexión Redis.
            Crea una conexión Redis utilizando los parámetros de configuración proporcionados,
            permite usar la conexión dentro del bloque `with` y luego se cierra automáticamente 
            al salir del bloque, asegurando que los recursos se liberen adecuadamente.
            Returns:
                Generator[redis.Redis, Any, Any]: Un generador que proporciona una conexión Redis. """
        connection: redis.Redis = redis.Redis(**self._redis_params)
        try:
            yield connection
        finally:
            connection.close()

    def __init__(self, host: str = "localhost", port: int = 6379, dr: bool = True, id: str = "Mutex"):
        """
        Inicializa el mutex en Redis.

        Si el mutex no existe, lo crea junto con su cola de tokens.

        Args:
            host (str): Dirección del servidor Redis.
            port (int): Puerto del servidor Redis.
            dr (bool): Si se deben decodificar las respuestas de Redis.
            id (str): Identificador único para el mutex.
        """
        self._redis_params: Dict[str, Any] = {
            'host': host,
            'port': port,
            'decode_responses': dr
        }
        self._mutex = "Mutex_redis_" + id
        self._mutexQ = "Mutex_Q_" + id
        with self.redis_connection() as r:            
            if not r.exists(self._mutex):
                r.set(self._mutex, "existo")    # Inicializa el mutex (es un string en redis)
                r.lpush(self._mutexQ, "token")  # Inicializa la cola de tokens (es una lista en redis)
            #else:
                #print(f"Mutex {self._mutex} ya existe, no se inicializa.")
                # Si el mutex ya existe, no lo inicializa nuevamente.

    def __enter__(self) -> None:
        """
        Adquiere el mutex al entrar en un bloque `with`.
        Bloquea hasta que un token esté disponible en la cola del mutex.
        """
        with self.redis_connection() as r:
            r.blpop(self._mutexQ)            # Bloqueante, elimina de la lista por izquierda

    def __exit__(self, exc_type: Optional[Type[BaseException]],
                 exc_value: Optional[BaseException],
                 traceback: Optional[BaseException]) -> Optional[bool]:
        """
        Libera el mutex al salir de un bloque `with`.

        Args:
            exc_type (Optional[Type[BaseException]]): Tipo de excepción, si ocurre.
            exc_value (Optional[BaseException]): Valor de la excepción, si ocurre.
            traceback (Optional[BaseException]): Rastreo de la excepción, si ocurre.

        Returns:
            Optional[bool]: False para no suprimir excepciones.
        """
        with self.redis_connection() as r:            
            r.lpush(self._mutexQ, "token")   # Agrega por izquierda en la lista
            
        return False

    def remove(self) -> None:
        """
        Elimina el mutex y su cola de tokens de Redis.
        """
        with self.redis_connection() as r:
            r.delete(self._mutexQ, self._mutex)


