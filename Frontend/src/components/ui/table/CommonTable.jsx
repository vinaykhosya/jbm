import { color } from "d3";
import React from "react";
import DataTable from "react-data-table-component";

const customStyles = {
  table: {
    style: {
      borderRadius: "10px",
      overflow: "hidden",
    },
  },
  headRow: {
    style: {
      backgroundColor: "#595A5B1A", 
      fontWeight: 500,
      fontSize: "17px",
      color:"#595A5B1A",
            minHeight: "55px",
      minHeight: "58px",

    },
  },
  rows: {
    style: {
      fontSize: "16px",
      minHeight: "55px",
    },
  },
  headCells: {
    style: {
      color: "#374151", 
    },
  },
};

const CommonDataTable = ({ columns, data, title = "", pagination = true }) => {
  return (
    <div className=" rounded-lg   py-0.5">
      <DataTable
        columns={columns}
        data={data}
        customStyles={customStyles}
        highlightOnHover
        pagination={pagination}
        persistTableHead
        responsive
      
      />
    </div>
  );
};

export default CommonDataTable;
