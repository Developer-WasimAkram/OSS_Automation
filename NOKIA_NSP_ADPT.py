import sys,json,os,traceback
sys.path.insert(0,os.getcwd())
from NSPURNs import *
import re

class nokiaNSPAdpt:
    def __init__(self,dest_dir=os.getcwd(),snapshot_filename="nokia_nsp_store",debug_level=False,):
        self.__debug=debug_level
        self.__nspTopology=os.path.join(dest_dir,snapshot_filename)
        self.__destdir=dest_dir
        self.__error=None
        #self.__checkDB()
        if os.path.isfile(self.__nspTopology):
            print("processing {}".format(self.__nspTopology))
           # try:
            self.checkTopoFile()
            #except Exception as e:
            #    self.__error=str(repr(e))
             #   print("Parsing error: Failed to parse")
    def cleanURN(self,urn):
        #print("Cleaning URN {}".format(urn))
        str_to_clean=["?"]
        for spec_char in str_to_clean:
            if urn.find(spec_char) > -1:
                urn=urn.split(spec_char)[0]
        return urn.strip()
            
    def writeToDestFile(self,content_list,idx,dest_filename):
        if not dest_filename:
            dest_filename=NSP_URN_MAPPER[idx]
        print("Writing to {}".format(dest_filename))
        with open(os.path.join(self.__destdir,dest_filename),"w+") as dfile:
            for line in content_list:
                dfile.write(line+"\n")


    def parse_PhysicalLink(self,line):
        with open(line,'r') as f:
            j_body=json.load(f)
        
        try:
            j_body=j_body["response"]['data']
            count=len(j_body)
            print(count)
        except Exception as e:
                errmessage=str(repr(e))
                print(errmessage)
                print("No more physical link  or reached end of NSP physical link")
                count=0
        for x in range(count):
            
            prikey=j_body[x].get('fdn','Key Not Available')
            name=j_body[x].get('name','Key Not Available')
            admin_status=j_body[x].get("adminState",'Key Not Available')
            if admin_status=="":
                admin_status="Missing"
            oper_status=j_body[x].get("operState", "Key Not Available")
            if oper_status=="":
                oper_status="Missing"
            objectDetails=j_body[x].get('objectDetails',[]) 
            if objectDetails:
                linkDiscoveredProtocol= objectDetails.get("linkDiscoveredFrom",'Key Not Available')
                if linkDiscoveredProtocol=='':
                    linkDiscoveredProtocol="Missing"
                linkType=objectDetails.get("linkType",'Key Not Available')
                if linkType=="":
                    linkType="Missing"
                
            endpoints=j_body[x].get('endpoints',[])
            
            if len(endpoints)==2:
                
                #endpoints A
                source_tp=endpoints[0].get('name','Key Not Available')
                if source_tp == "":
                    source_tp="Missing"
                
                source_tp_type=endpoints[0].get('type','Key Not Available')
                if source_tp_type=="":
                    source_tp_type="Missing"
                source_node=endpoints[0].get('parentNeId','Key Not Available')
                if source_node=="":
                    source_node="Missing"
                #endpoints B
                destination_tp=endpoints[1].get('name','Key Not Available')
                if destination_tp == "":
                    destination_tp="Missing"
                
                destination_tp_type=endpoints[1].get('type','Key Not Available')
                if destination_tp_type=="":
                    destination_tp_type='Missing'
                
                destination_node=endpoints[1].get('parentNeId','Key Not Available')
                if destination_node=="":
                    destination_node="Missing"
                
            line="prikey: {},Link_name:{},admin_status:{},oper_status:{},linkDiscoveryProtocol:{},link_type:{},source_tp:{},source_tp_type:{} ,source_node:{},destination_tp: {},destination_tp_type:{},destination_node:{}".format(prikey,name,admin_status,oper_status ,linkDiscoveredProtocol,linkType,source_tp,source_tp_type,source_node, destination_tp,destination_tp_type,destination_node)
            yield line 
            
    def parse_AggPort(self,line):
        with open(line,'r') as f:
            data=json.load(f)
            
        try:
            j_body=data["nsp-equipment:lag"]
            count=len(j_body)
            print(count)
        except Exception as e:
                errmessage=str(repr(e))
                print(errmessage)
                print("No more Aggregate Port")
                count=0
                
        for x in range(count):
            lag_id=j_body[x].get('lag-id','Key Not Available')
            if lag_id=="" or lag_id==None:
                lag_id="Missing"
            
            
            lag_name=j_body[x].get("name",'Key Not Available')
            if lag_name=="" or lag_name==None:
                lag_name="Missing"
            
            
            oper_status = j_body[x].get("oper-state","Key Not Available")
            if oper_status=="" or oper_status==None:    
                oper_status="Missing"
            
            
            ne_id=j_body[x].get('ne-id','Key Not Available')
            if ne_id=="" or ne_id ==None:
                ne_id="Missing"
            
            
            ne_name=j_body[x].get('ne-name','Key Not Available')
            if ne_name=="" or ne_name==None:
                ne_name="Missing"
            description=j_body[x].get('description','Key Not Available')
            if description=="" or description==None:
                description="Missing"
            
            line='lag_name:{},lag_id:{},Description:{} oper_status{},device_ip:{},device_name{}'.format(lag_name,lag_id,description,oper_status,ne_id,ne_name)
            print(line)
            yield line
                    
     # Parsing logical port 
    def parse_Logical_Port(self,line):
        with open(line,'r') as f:
            data=json.load(f)
            
        try:
            j_body=data["nsp-inventory:output"]["data"]
            count=len(j_body)
            print(count)
        except Exception as e:
                errmessage=str(repr(e))
                print(errmessage)
                print("No more R_logical portPort")
                count=0
                
        for x in range(count):
            
            address_body=j_body[x]['openconfig-if-ip:ipv4']["addresses"]['address']
            if len(address_body)>0:
                logical_ip_address=address_body[0]['config'].get('ip','Key Not Available')
                if logical_ip_address=="" or logical_ip_address==None:
                    logical_ip_address="Missing"
                prefix=address_body[0]['config'].get('prefix-length','Key Not Available')
                if prefix=="" or prefix==None:
                    prefix="Missing"
                node_id=address_body[0]['config']['@'].get('nsp-model:network-id','Key Not Available')
                if node_id=="" or node_id==None:
                    node_id="Missing"
                name=j_body[x]['state'].get('name','Key Not Available')
                if name=="" or name==None:
                    name="Missing"
                oper_status=j_body[x]['state'].get('oper-status','Key Not Available')
                if oper_status=="" or oper_status==None:
                    oper_status="Missing"
            
                line='node_id:{},R_logical_portName:{},ip_address:{}/{},oper_sttaus:{}'.format(node_id,name,logical_ip_address,prefix,oper_status)
                print(line)
                yield line
    # Parsing Physical port
    def parse_Physical_Port(self,line):
        with open(line,'r') as f:
            data=json.load(f)
            
        try:
            j_body=data["nsp-equipment:port"]
            count=len(j_body)
            print(count)
        except Exception as e:
                errmessage=str(repr(e))
                print(errmessage)
                print("No more Physical Port")
                count=0
        for x in range(count):
            oper_status = j_body[x].get("oper-state","Key Not Available")
            if oper_status=="" or oper_status==None:
                oper_status="Missing"
            
            
            device_ip=j_body[x].get('ne-id','Not avaialbe')
            if device_ip=="" or device_ip==None:
                device_ip="Missing"
            
            
            device_name=j_body[x].get('ne-name','Not avaialbe')
            if device_name=="" or device_name==None:
                device_name="Missing"
            
            
            port_name=j_body[x].get('name','Not avaialbe')
            if port_name=="" or port_name==None:
                port_name="Missing"
            
            
            port_mode=j_body[x]['port-details'][0].get('port-mode','Not avaialbe')
            if port_mode=="" or port_mode==None:
                port_mode="Missing"
            
            
            mtu_value=j_body[x]['port-details'][0].get('mtu-value','Not avaialbe')
            if mtu_value=="" or mtu_value==None:
                mtu_value="Missing"
            
            
            port_type=j_body[x]['port-details'][0].get('port-type','Not avaialbe')
            if port_type=="" or port_type==None:
                port_type="Missing"
            actual_rate=(j_body[x]['port-details'][0].get('actual-rate','Not avaialbe'))//1000
            if actual_rate=="" or actual_rate==None:
                actual_rate="Missing"
                
            description=j_body[x].get('description','Not avaialbe')
            if description=="" or description==None:
                description="Missing"
            
            
            line="port_name:{},Description:{} oper_status:{},device_ip:{},device_name:{},port_mode:{},mtu_value:{},speed:{}.gb,port_type:{}".format(port_name,description,oper_status,device_ip,device_name,port_mode,mtu_value,actual_rate//1000,port_type)
            print(line)
            
            
        
        
    def parse_Nodes(self,line):
        with open(line,'r') as f:
            data=json.load(f)
            
        try:
            j_body=data["nsp-equipment:network-element"]
            count=len(j_body)
            #print(count)
        except Exception as e:
                errmessage=str(repr(e))
                print(errmessage)
                print("No more Physical Port")
                count=0
                
        for x in range(count):
            device_ip=j_body[x].get('ip-address','Key Not Available') 
            if device_ip=="":
                device_ip="Missing"
            device_name=j_body[x].get('name','Key Not Available') 
            if device_name=="":
                device_name=="Missing"
            device_type=j_body[x].get('type','Key Not Available') 
            if device_type=="":
                device_type="Missing"
            mac_address=j_body[x].get('mac-address','Key Not Available') 
            if mac_address=="" or mac_address==None or mac_address=='null':
                mac_address=="Missing"
                
            Software_version=j_body[x].get('version','Key Not Available')
            if Software_version=="":
                Software_version="Missing" 
            managed_status=j_body[x].get('managed-state','Key Not Available') 
            if managed_status=="":
                managed_status="Missing"
            oper_status=j_body[x].get('oper-state','Key Not Available') 
            if oper_status=="":
                oper_status="Missing"
            admin_status=j_body[x].get('admin-state','Key Not Available') 
            if admin_status=="":
                admin_status="Missing"
            
            
            
            line="Device_Name:{},Device_IP:{},Device_type:{} Software_version:{} Physical address {} Managed_status :{} Operational status:{} admin_status:{}".format(device_name,device_ip,device_type,Software_version,mac_address,managed_status,oper_status,admin_status)
            print(line)
            
            
        
     
    def parseFan(self,line):
        with open(line,'r') as f:
            data=json.load(f)
            
        try:
            j_body=data["nsp-equipment:fan"]
            count=len(j_body)
            #print(count)
        except Exception as e:
                errmessage=str(repr(e))
                print(errmessage)
                print("No more Fan entry")
                count=0
                
        for x in range(count):
            device_ip=j_body[x].get('ne-id','Key Not Available') 
            if device_ip=="" or device_ip==None:
                device_ip="Missing"
            fan_name=j_body[x].get('name','Key Not Available') 
            if fan_name=="" or fan_name==None:
                fan_name=="Missing"
            device_name=j_body[x].get('ne-name','Key Not Available') 
            if device_name=="" or device_name==None:
                device_name="Missing"
            mac_address=j_body[x].get('mac-address','Key Not Available') 
        
            if  mac_address=="" or mac_address==None:
                mac_address=="Missing"
            oper_status=j_body[x].get('oper-state','Key Not Available') 
            if oper_status=="" or oper_status==None:
                oper_status="Missing"
            admin_status=j_body[x].get('admin-state','Key Not Available') 
            if admin_status=="" or admin_status==None:
                admin_status="Missing"
            
            line="Device_name :{} Device_ip:{} Fan_name:{} physical address:{} operational_status:{} admin_status:{}".format(device_name,device_ip,fan_name,mac_address,oper_status,admin_status)
            print(line)
            
    #parseFan(line='Data_API-Response/fan/FAN.json')
    def parse_Card(self,line):
        with open(line,'r') as f:
            data=json.load(f)
            
        try:
            j_body=data["nsp-equipment:card"]
            count=len(j_body)
            
        except Exception as e:
                errmessage=str(repr(e))
                print(errmessage)
                print("No more card entry")
                count=0
                
        for x in range(count):
            device_name=j_body[x].get('ne-name','Key Not Available')
            if device_name==None or device_name=="":
                device_name="Missing"
            device_ip=j_body[x].get('ne-id','Key Not Available')
            if device_ip==None or device_ip=="":
                device_ip="Missing"
            card_name=j_body[x].get('name','Key Not Available')
            if card_name==None or card_name=="":
                card_name="Missing"
            component_id=j_body[x].get('component-id','Key Not Available')
            if component_id==None or component_id=='':
                component_id='Missing'
            part_number=j_body[x].get('part-number','Key Not Available')
            if part_number==None or part_number=="":
                part_number="Missing"
            serial_num=j_body[x].get('serial-num','Key Not Available')
            if serial_num==None or serial_num=="":
                serial_num="Missing"
        
            line="card_name:{} device_name:{} device-ip: {} component_id: {} part_number: {} serial_number: {} ".format(card_name,device_name,device_ip,component_id,part_number,serial_num)
            print(line)    
        
    #parseCard(line='Data_API-Response/card/card.json') 
    def parse_powerSupply(self,line):
        with open(line,'r') as f:
            data=json.load(f)
        try:
            j_body=data["nsp-equipment:power-supply"]
            count=len(j_body)
            
        except Exception as e:
            error_message=str(repr(e))
            print(error_message)
            count=0
            
        for x in range(count):
            device_name=j_body[x].get('ne-name','Key Not Available')
            if device_name==None or device_name=="":
                device_name="Missing"
            device_ip=j_body[x].get('ne-id','Key Not Available')
            if device_ip==None or device_ip=="":
                device_ip="Missing"
            pwr_card_name=j_body[x].get('name','Key Not Available')
            if pwr_card_name==None or pwr_card_name=="":
                card_name="Missing"
            component_id=j_body[x].get('component-id','Key Not Available')
            if component_id==None or component_id=='':
                component_id='Missing'
            part_number=j_body[x].get('part-number','Key Not Available')
            if part_number==None or part_number=="":
                part_number="Missing"
            serial_num=j_body[x].get('serial-num','Key Not Available')
            if serial_num==None or serial_num=="":
                serial_num="Missing"
                
            description=j_body[x].get('description','Key Not Available')
            if description==None or description=="":
                description="Missing"
            line="Power_card_name:{} Description:{} device_name:{} device-ip: {} component_id: {} part_number: {} serial_number: {} ".format(pwr_card_name,description,device_name,device_ip,component_id,part_number,serial_num)
            print(line) 
    #parsepwoerSupply(line='Data_API-Response/pwr/pwr.json')    

    def parse_LSP(self,line):
        with open(line,'r') as f:
            data=json.load(f)
            
        try:
            j_body=data["ietf-te:tunnel"]
            count=len(j_body)
            print(count)
        except Exception as e:
                errmessage=str(repr(e))
                print(errmessage)
                print("No more tunnels")
                count=0
        for x in range(count):
            name=j_body[x].get('name','Key Not Available')
            if name=="" or name==None:
                name="Missing"
            operational_status= j_body[x].get("operational-state",'Key Not Available')
            if operational_status=="" or operational_status==None:
                operational_status="Missing"
            
            admin_status= j_body[x].get("admin-state",'Key Not Available')
            if admin_status=="" or admin_status==None:
                admin_status="Missing"
            
            
            source_node_ip=j_body[x].get('source','Key Not Available')
            if source_node_ip=="" or source_node_ip==None:
                source_node_ip="Missing"
            destination_node_ip=j_body[x].get('destination','Key Not Available')
            if destination_node_ip=="" or destination_node_ip==None:
                destination_node_ip="Missing"
            lsp_signaling_type="sr" if "ietf-te-types:path-setup-sr" in j_body[x].get('signaling-type','Key Not Available') else 'rsvp'
            if lsp_signaling_type=="" or lsp_signaling_type==None:
                lsp_signaling_type="Missing"
            
            
            
            line='lsp_name :{},admin_status:{},operational_status:{},source_ip:{},destination_ip:{},signaling_type:{}'.format(name,admin_status,operational_status,source_node_ip,destination_node_ip,lsp_signaling_type)
            print(line)
            
    
    def parse_Topologylink(line):
       
        j_body = json.load(f)
        
        try:
            j_body = j_body["ietf-network:network"][0]["ietf-network-topology:link"]
            count = len(j_body)
            print(count)
        except Exception as e:
            errmessage = str(repr(e))
            print(errmessage)
            print("No more topology link or reached end of NSP topology link")
            count = 0
        
        for x in range(count):
            link_id = j_body[x].get('link-id', 'Key Not Available').replace('--l2', '')
            if link_id == "" or link_id==None:
                link_id = "Missing"
            source = j_body[x].get('source', {})
            
            if source:
                src_node = j_body[x].get('source', {}).get('source-node', 'Key Not Available')
                match = re.search(r"node-id='([^']*)'", src_node)
                if match:
                    source_node = match.group(1)
                else:
                    source_node = "Missing"
                src_tp=j_body[x]['source'].get('source-tp', 'Key Not Available')
                match= re.search(r"tp-id='([^']*)'", src_tp)
                if match:
                    source_tp = match.group(1)
                else:
                    source_tp = "Missing"
            destination = j_body[x].get('destination', {})      
            if destination:
                dest_node = j_body[x].get('destination', {}).get('dest-node', 'Key Not Available')
                match = re.search(r"node-id='([^']*)'", dest_node)
                if match:
                    dest_node = match.group(1)
                else:
                    dest_node = "Missing"
                dest_tp=j_body[x]['destination'].get('dest-tp', 'Key Not Available')
                match= re.search(r"tp-id='([^']*)'", dest_tp)
                if match:
                    dest_tp = match.group(1)
                else:
                    dest_tp = "Missing"
            metric= j_body[x]["ietf-te-topology:te"]["te-link-attributes"].get('te-igp-metric', 'Key Not Available')
            if metric == "" or metric==None:
                metric = "Missing"
            
            
            line="link_id: {}, source_node: {}, source_tp: {}, destination_node: {}, destination_tp: {} igp_metric {}".format(link_id, source_node, source_tp, dest_node, dest_tp,metric)
            print(line) 
            yield line
    
    
    def parseJson(self,line,idx):
        
        if idx==0:
            for line in self.parse_Nodes(line):
                print("NSP Node parsing")
                yield line
            
        elif idx==1:
            for line in self.parse_Shelf(line):
                print("NSP SHELF parsing")
                yield line
        elif idx==2:
            for line in self.parse_Card(line):
                print("NSP CARD parsing")
                yield line
        
        elif idx==3:
            for line in self.parse_Fan(line):
                print("NSP FAN parsing")
                yield line
            
        elif idx==4:
            for line in self.parse_powerSupply(line):
                print("NSP PowerSupply parsing")
                yield line
            
        elif idx==5:
            for line in self.parse_Physical_Port(line):
                print("NSP Physical port parsing")
                yield line

        elif idx==6:
            for line in self.parse_AggPort(line):
                print("NSP Aggregate port parsing")
                yield line
           
        elif idx==7:
            for line in self.parse_Logical_Port(line):
                print("NSP logical port parsing")
                yield line
       
        elif idx==8:
            for line in self.parse_PhysicalLink(line):
                print("NSP physical link parsing")
                yield line
            
        elif idx==9:
            for line in self.parse_LSP(line):
                print("NSP LSP link parsing")
                yield line
        elif idx==10:
            pass
        elif idx==11:
            pass
        elif idx==12:
            pass
        elif idx==13:
            pass

        elif idx==14:
            pass
        elif idx==15:
            pass
        elif idx==16:
            pass
    
    
    def checkTopoFile(self):
        prev_found_idx=None
        json_flag=False
        content_list=[]
        with open(self.__nspTopology) as nsptopo:
            for line in nsptopo:
                if json_flag:
                    for each_entry in self.parseJson(line,found_idx):
                           print(each_entry)
                           content_list.append(each_entry)
                    json_flag=False
                    continue
                if line.startswith("URN:"):
                    fixed_URN=self.cleanURN(":".join(line.split(":443")[1:]))
                    #print(fixed_URN)
                    found_idx=NSP_URN_LIST.index(fixed_URN)
                    #if prev_found_idx is None:     # When index set to 0 this evaluates to TRUE, Issue.
                    prev_found_idx=found_idx
                elif line.startswith("Body"):
                    json_flag=True  
        self.writeToDestFile(content_list,found_idx,None)  
        content_list=[]      
if __name__=="__main__":
    obj=nokiaNSPAdpt("/Users/wasima/Desktop/Nokia_Store_File","nokia_nsp_store",True)
    #print(obj.checkError)