// import React, { useState } from "react";
// import AnalyticsIcon from "../../../svg/Calender";
// import MealItemIcon from "../../../svg/Calender";
// import TimelineIcon from "../../../svg/Calender";
// import SettingsIcon from "../../../svg/Calender";
// import ChevronDownIcon from "../../../svg/Calender";
// import ChevronUpIcon from "../../../svg/Calender";

// const Sidebar = ({ expanded }) => {
//   const [settingsOpen, setSettingsOpen] = useState(false);

//   return (
//     <div
//       className={`bg-white h-screen  transition-all duration-300 ${
//         expanded ? "w-60" : "w-20"
//       }`}
//     >
//       <div className="flex flex-col p-3 gap-2 ">
//         <SidebarItem icon={<AnalyticsIcon />} label="Analytics" expanded={expanded} />
//         <SidebarItem icon={<MealItemIcon />} label="Meal Item" expanded={expanded} />
//         <SidebarItem icon={<TimelineIcon />} label="Meal Timeline" expanded={expanded} />

//         <div className="relative h-full ">
//           <div
//             className="flex items-center gap-3 p-2 rounded-md hover:bg-gray-100 cursor-pointer"
//             onClick={() => expanded && setSettingsOpen(prev => !prev)}
//           >
//             <SettingsIcon />
//             {expanded && (
//               <>
//                 <span className="">Settings</span>
//                 {settingsOpen ? <ChevronUpIcon /> : <ChevronDownIcon />}
//               </>
//             )}
//           </div>

//           {expanded && settingsOpen && (
//             <div className=" mt-1 flex flex-col gap-1  text-gray-700 border rounded-lg p-3 w-full">
//               <div className="cursor-pointer hover:text-blue-600">Profile</div>
//               <div className="cursor-pointer hover:text-blue-600">Logout</div>
//             </div>
//           )}
//         </div>
//       </div>
//     </div>
//   );
// };

// const SidebarItem = ({ icon, label, expanded }) => (
//   <div className="flex items-center gap-3 p-2 rounded-lg hover:bg-gray-100 cursor-pointer">
//     {icon}
//     {expanded && <span className="">{label}</span>}
//   </div>
// );

// export default Sidebar;
import React, { useState } from "react";
import AnalyticsIcon from "../../../svg/Analytics";
import MealItemIcon from "../../../svg/Calender";
import TimelineIcon from "../../../svg/MealTimeline";
import SettingsIcon from "../../../svg/Setting";
import ChevronDownIcon from "../../../svg/Calender";
import ChevronUpIcon from "../../../svg/Calender";
import Menu from "../../../svg/Menu";
import Meal from "../../../svg/Meal";
import Inventory from "../../../svg/Inventory";
import ConfigureWorking from "../../../svg/ConfigureWorking";
import Notification from "../../../svg/Notification";

const Sidebar = ({ expanded }) => {
  const [settingsOpen, setSettingsOpen] = useState(false);

  return (
    <div
      className={`bg-white  h-screen transition-all text-darkGray duration-300 ${
        expanded ? "w-64" : "w-20"
      } relative`}
    >
      <div className="flex flex-col p-3 gap-2">
        <SidebarItem
          icon={<AnalyticsIcon />}
          label="Analytics"
          expanded={expanded}
        />
        
        <SidebarItem
          icon={<TimelineIcon />}
          label="Meal Timeline"
          expanded={expanded}
        />

        <div className="relative">
          <div
            className="flex items-center gap-3 p-2 rounded-lg hover:bg-gray-100 cursor-pointer"
            onClick={() => expanded && setSettingsOpen((prev) => !prev)}
            title={!expanded ? "Settings" : undefined}
          >
            <SettingsIcon />
            {expanded && (
              <>
                <span>Settings</span>
                {settingsOpen ? <ChevronUpIcon /> : <ChevronDownIcon />}
              </>
            )}
          </div>
          {expanded && settingsOpen && (
            <div className="mt-1 ml-2 flex flex-col  gap-2  text-gray-300 border border-darkGray/50 rounded-lg px-3 py-5 w-[90%] bg-gray-50 ">
              <div className="flex items-center gap-4 cursor-pointer hover:text-blue-600 ">
               <Menu/>
                <span>Menu</span>
              </div>
              <div className="flex items-center gap-4 cursor-pointer hover:text-blue-600">
                <Meal/>
                <span>Meal</span>
              </div>
              <div className="flex items-center gap-4 cursor-pointer hover:text-blue-600">
                <Inventory/>
                <span>Inventory Management</span>
              </div>
              <div className="flex items-center gap-4 cursor-pointer hover:text-blue-600">
               <ConfigureWorking/>
                <span>Configure Working Days</span>
              </div>
              <div className="flex items-center gap-4 cursor-pointer hover:text-blue-600">
              <Notification/>
                <span>Notification</span>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

const SidebarItem = ({ icon, label, expanded }) => (
  <div
    className="relative group flex items-center gap-3 p-2 rounded-lg hover:bg-gray-100 cursor-pointer"
    title={!expanded ? label : undefined}
  >
    {icon}
    {expanded && <span>{label}</span>}

    {/* Tooltip for collapsed mode */}
    {!expanded && (
      <span className="absolute left-full top-1/2 -translate-y-1/2 ml-2 whitespace-nowrap rounded bg-black text-white text-xs px-2 py-1 opacity-0 group-hover:opacity-100 transition-opacity">
        {label}
      </span>
    )}
  </div>
);

export default Sidebar;
