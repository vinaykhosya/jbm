import React from "react";
import Calender from "../../../svg/Calender";
import Notification from "../../../svg/Notification";

const Navbar = ({ toggleSidebar }) => {
  return (
    <div className="bg-white p-4 flex justify-between items-center shadow">
      <div className="flex items-center gap-4">
        <img
          src="./dashboard-icon.svg"
          alt="Dashboard Icon"
          onClick={toggleSidebar}
          className="cursor-pointer "
        />
        <img src="./jbm-logo.svg" alt="JBM Logo" className="w-24" />
      </div>

      <div className="flex items-center gap-6">
        <div className="flex items-center gap-2">
          <Calender />
          <div className="text-sm">
            <p>10th June, 2025</p>
            <p>9:35 AM</p>
          </div>
        </div>
        <Notification />
        <div className="flex items-center gap-2">
          <p className="p-2 bg-lightPrimary rounded-full">UN</p>
          <div>
            <p>UserName@thirdeye.ai</p>
            <p>Plant: J7 - Id: 1022</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Navbar;
