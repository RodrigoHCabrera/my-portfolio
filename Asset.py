class Asset:
    
    valid_types = ["crypto", "reit", "stock"]

    def __init__(self, name, asset_type):
        
        self.name = name
        
        asset_type = asset_type.lower() 
        
        if asset_type in self.valid_types:
            self.asset_type = asset_type
        else:
            raise ValueError(f"Your asset type is not valid {asset_type}, choose a valid one {self.valid_types}")
                
    def info(self):
        info_details = (f"""
              Asset 
              name: {self.name}
              type: {self.asset_type}
              """)
        return info_details