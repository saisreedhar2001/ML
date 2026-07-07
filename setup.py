from setuptools import find_packages,setup
from typing import List

HYPHEN_DOT_E ='-e .'
def get_requirements(file_pat:str) -> List[str]:
    requirements =[]
    with open(file_pat) as file_obj:
        requirements=file_obj.readlines()
        requirements=[req.replace("\n"," ") for req in requirements]
        
        if HYPHEN_DOT_E in requirements:
            requirements.remove(HYPHEN_DOT_E)
            
    return requirements

setup(
    name='MLProject',
    version='0.0.1',
    author='Sai',
    author_email='saisreedhar2001@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt'),
    
)