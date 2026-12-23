> Columns of the node table and their meaning.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.annotation.NODE_COLUMNS.html

# nocad.annotation.NODE_COLUMNS

nocad.annotation.NODE_COLUMNS={'classes':'space-separatedcategoricalroles','control_cactus':'stem,budorunattachedinthecontrolcacti','control_cactus_input':'inputofthecactusthenodebelongsto','control_depth':'distancefromthenearestdrivernode(-1:unreachable)','control_level':'componentsonthelongestchainfromasourcecomponent','control_region':'nearestdrivernode','control_role':'critical,intermittentorredundantacrossallmaximummatchings','driver':'receivesaninput','driver_type':'source,external,internalorinaccessible(driversonly)','in_degree':'numberofparents(self-loopexcluded)','inputs':'namesoftheinputsactingonthenode(u1,u2,...)','io_role':'driver,sensor,driver+sensororstate','label':'nodename','observation_cactus':'stem,budorunattachedintheobservationcacti','observation_depth':'distancetothenearestsensornode(-1:nonereached)','observation_level':'componentsonthelongestchaintoasinkcomponent','observation_region':'nearestsensornode','observation_role':'thesameonthereversednetwork','out_degree':'numberofchildren(self-loopexcluded)','outputs':'namesoftheoutputsreadingthenode(y1,y2,...)','scc':'stronglyconnectedcomponent(topologicalindex)','scc_size':'numberofnodesofitscomponent','self_loop':'hasaself-loop','sensor':'ismeasuredbyanoutput','sensor_type':'thesameforsensors','sink_component':'itscomponenthasnooutgoingedge','source_component':'itscomponenthasnoincomingedge'}

Columns of the node table and their meaning.
