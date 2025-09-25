import logging

class ApplicationLogger:
    _default_log_level = logging.INFO

    def __init__(self):
        # Configuração global básica (você pode customizar formato e nível)
        logging.basicConfig(
            level=self._default_log_level,
            format="%(asctime)s [%(levelname)s] [%(classname)s] %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        # Logger base da aplicação
        self.logger = logging.getLogger("ApplicationLogger")
    
    def get_logger(self, class_context: str = None):
        if class_context:
            return logging.LoggerAdapter(self.logger, {'classname': class_context})
        return logging.LoggerAdapter(self.logger, {'classname': 'UnknownClass'})