    // Files are local to the launcher. Cache only one block of motion data.
    function localScript(file){
      return new Promise((resolve,reject)=>{
        const script=document.createElement("script");
        script.src=file;
        const finish=ok=>{
          clearTimeout(timer);script.remove();
          if(ok)resolve();else reject(Error("Could not load "+file));
        };
        const timer=setTimeout(()=>finish(false),15000);
        script.onload=()=>finish(true);script.onerror=()=>finish(false);
        document.head.append(script);
      });
    }
    function modelLibrary(){
      if(!window.rc35Library)window.rc35Library=localScript("rc35-model.js").then(()=>{
        if(!window.RC35Data)throw Error("Missing mobile model");
        return window.RC35Data;
      }).catch(error=>{window.rc35Library=null;throw error;});
      return window.rc35Library;
    }
    async function motionBlock(index){
      if(!Number.isInteger(index))throw Error("No 3D track");
      const cache=window.rc35Block;
      if(cache?.index===index)return cache.promise;
      const entry={index};
      window.rc35Block=entry;
      window.RC35Load=(id,rows)=>{if(id===window.rc35Block.index)window.rc35Block.rows=rows;};
      entry.promise=localScript("rc35-rig-"+index+".js").then(()=>entry.rows).catch(err=>{
        if(window.rc35Block===entry)window.rc35Block=null;
        throw err;
      });
      return entry.promise;
    }
