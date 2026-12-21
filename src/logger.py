import logging
import os
from datetime import datetime
import sys 

from exception import CustomException

LOG_FILE = f'{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log'
log_path = os.path.join(os.getcwd(),"logs",LOG_FILE)
os.makedirs(log_path,exist_ok=True)


LOG_FILE_PATH = os.path.join(log_path,LOG_FILE)

logging.basicConfig(
    filename=LOG_FILE_PATH,
    format="%(asctime)s | %(levelname)-8s | %(name)s:%(funcName)s:%(lineno)d - %(message)s",
    level=logging.INFO,
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Test code
# if __name__ == "__main__":
#     try:
#         a=1/0
#         logging.info(f'The result: {a}')
#     except Exception as e:
#         logging.error(f'The error message is {str(e)}')
#         raise CustomException(e, sys)
    
#     logging.info('Logging started')