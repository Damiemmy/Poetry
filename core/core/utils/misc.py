import yaml

def yaml_coerce(value):
    #convert Value to Proper Python
    #yaml.load returns a python object(we are just creating a quick yaml data with a dummy)
    #converts string dict "{'apples':1,'bacon':2}" to python dict
    #useful because sometimes we need to stringify settings this way (like in Dockerfiles)
    if isinstance(value,str):
        return yaml.load(f'dummy:{value}',Loader=yaml.SaveLoader)['dummy']
    
    return value
