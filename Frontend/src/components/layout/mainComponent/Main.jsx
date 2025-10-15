import React, { useState } from "react";
import { Outlet } from "react-router-dom";
import Sidebar from "../sidebar/Sidebar";
import Navbar from "../navbar/Navbar";


const DashboardLayout = () => {
   const [sidebarExpanded, setSidebarExpanded] = useState(false);


  return (
    <div className="bg-grey h-screen ">
        <Navbar toggleSidebar={() => setSidebarExpanded(prev => !prev)} />

      <div className="flex">
              <Sidebar expanded={sidebarExpanded} />

        <div className={`w-full bg-grey h-full px-3  pt-[20px]`}>
          <Outlet />
        </div>
      </div>
    </div>
  );
};

export default DashboardLayout;